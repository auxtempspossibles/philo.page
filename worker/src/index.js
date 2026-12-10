/**
 * Relais Cloudflare Worker pour le formulaire de contribution de philo.page.
 * Reçoit les propositions depuis https://philo.page/contribuer/, vérifie CORS,
 * honeypot et Cloudflare Turnstile, puis ouvre une Issue sur GitHub.
 *
 * Secrets à configurer sur le Worker (jamais dans le code) :
 *   - GITHUB_TOKEN          : Fine-Grained PAT GitHub (Issues: Read & Write sur le dépôt cible)
 *   - TURNSTILE_SECRET_KEY  : Clé secrète du widget Cloudflare Turnstile
 */

const MAX_BODY_BYTES = 16 * 1024;

const KIND_MAP = {
  erreur: { prefix: 'Correction', label: 'Corriger une erreur' },
  idee: { prefix: 'Proposition', label: 'Proposer un sujet' },
  source: { prefix: 'Enrichissement', label: 'Enrichir avec une source' },
};

function parseCsvSet(value) {
  return new Set(
    String(value || '')
      .split(',')
      .map((item) => item.trim())
      .filter(Boolean)
  );
}

function corsHeaders(origin, allowedOrigins) {
  const headers = {
    'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400',
    Vary: 'Origin',
  };
  if (origin && allowedOrigins.has(origin)) {
    headers['Access-Control-Allow-Origin'] = origin;
  }
  return headers;
}

function jsonResponse(payload, status, extraHeaders = {}) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
      ...extraHeaders,
    },
  });
}

function cleanSingleLine(value, maxLen) {
  return String(value || '')
    .replace(/[\r\n\t]+/g, ' ')
    .replace(/\s{2,}/g, ' ')
    .trim()
    .slice(0, maxLen);
}

function cleanMultiLine(value, maxLen) {
  return String(value || '')
    .replace(/\r\n/g, '\n')
    .replace(/\r/g, '\n')
    .trim()
    .slice(0, maxLen);
}

function validatePageUrl(raw) {
  const trimmed = String(raw || '').trim();
  if (!trimmed) return '';
  try {
    const parsed = new URL(trimmed);
    if (
      parsed.protocol === 'https:' &&
      (parsed.hostname === 'philo.page' || parsed.hostname === 'www.philo.page')
    ) {
      return parsed.toString();
    }
  } catch {
    return '';
  }
  return '';
}

export function validatePayload(raw) {
  if (!raw || typeof raw !== 'object') {
    return { error: 'Format de requête invalide.' };
  }

  const honeypot = String(raw.website || '').trim();
  if (honeypot.length > 0) {
    return { isBot: true };
  }

  const kindKey = String(raw.kind || '').trim();
  const kind = KIND_MAP[kindKey];
  if (!kind) {
    return { error: 'Type de proposition invalide.' };
  }

  const subject = cleanSingleLine(raw.subject, 160);
  if (subject.length < 2) {
    return { error: 'Veuillez indiquer la fiche ou le sujet concerné (2 caractères minimum).' };
  }

  const details = cleanMultiLine(raw.details, 4000);
  if (details.length < 10) {
    return { error: 'Veuillez décrire votre proposition (10 caractères minimum).' };
  }

  const source = cleanMultiLine(raw.source, 500);
  const pseudo = cleanSingleLine(raw.pseudo, 60);
  const pageUrl = validatePageUrl(raw.pageUrl);
  const turnstileToken = typeof raw.turnstileToken === 'string' ? raw.turnstileToken.trim() : '';

  return {
    data: {
      kindKey,
      prefix: kind.prefix,
      kindLabel: kind.label,
      subject,
      details,
      source,
      pseudo,
      pageUrl,
      turnstileToken,
    },
  };
}

export function formatIssue(data) {
  const title = `${data.prefix} : ${data.subject}`;
  const metaLines = [
    `**Type** : ${data.prefix} (${data.kindLabel})`,
    `**Fiche / sujet** : ${data.subject}`,
  ];
  if (data.pageUrl) {
    metaLines.push(`**Page d'origine** : ${data.pageUrl}`);
  }
  metaLines.push(
    `**Proposé par** : ${data.pseudo || 'Lecteur anonyme'} *(via le formulaire philo.page)*`
  );

  const body = [
    ...metaLines,
    '',
    '### Proposition',
    data.details,
    '',
    '### Source(s) mentionnée(s)',
    data.source || '*(non précisée)*',
  ].join('\n');

  return { title, body };
}

async function verifyTurnstile({ token, secret, remoteIp, expectedHostnames, expectedAction }) {
  if (!token || token.length > 2048 || expectedHostnames.size === 0) {
    return false;
  }

  const form = new URLSearchParams({
    secret,
    response: token,
    idempotency_key: crypto.randomUUID(),
  });
  if (remoteIp) {
    form.set('remoteip', remoteIp);
  }

  const res = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: form,
  });

  if (!res.ok) return false;
  const result = await res.json();

  if (result.success !== true) return false;
  if (expectedAction && result.action !== expectedAction) return false;
  if (!expectedHostnames.has(result.hostname)) return false;
  return true;
}

export async function handleRequest(request, env) {
  const url = new URL(request.url);
  const origin = request.headers.get('Origin') || '';
  const allowedOrigins = parseCsvSet(
    env.ALLOWED_ORIGINS || 'https://philo.page,https://www.philo.page'
  );
  if (env.ALLOW_LOCALHOST === 'true') {
    allowedOrigins.add('http://localhost:4321');
    allowedOrigins.add('http://127.0.0.1:4321');
  }
  const headers = corsHeaders(origin, allowedOrigins);

  if (request.method === 'OPTIONS') {
    if (origin && !allowedOrigins.has(origin)) {
      return new Response(null, { status: 403, headers });
    }
    return new Response(null, { status: 204, headers });
  }

  if (request.method === 'GET' && (url.pathname === '/health' || url.pathname === '/')) {
    return jsonResponse(
      {
        ok: true,
        service: 'philo-page-contrib',
        ready: Boolean(env.GITHUB_TOKEN),
        turnstile: Boolean(env.TURNSTILE_SECRET_KEY),
      },
      200,
      headers
    );
  }

  if (request.method !== 'POST' || (url.pathname !== '/' && url.pathname !== '/proposer')) {
    return jsonResponse({ ok: false, error: 'Route non autorisée.' }, 405, headers);
  }

  if (!origin || !allowedOrigins.has(origin)) {
    return jsonResponse({ ok: false, error: 'Origine non autorisée.' }, 403, headers);
  }

  const contentLength = Number(request.headers.get('Content-Length') || '0');
  if (contentLength > MAX_BODY_BYTES) {
    return jsonResponse({ ok: false, error: 'Message trop volumineux.' }, 413, headers);
  }

  let rawBody;
  try {
    const text = await request.text();
    if (text.length > MAX_BODY_BYTES) {
      return jsonResponse({ ok: false, error: 'Message trop volumineux.' }, 413, headers);
    }
    rawBody = JSON.parse(text);
  } catch {
    return jsonResponse({ ok: false, error: 'Corps JSON invalide.' }, 400, headers);
  }

  const checked = validatePayload(rawBody);
  if (checked.isBot) {
    return jsonResponse({ ok: true, accepted: true }, 200, headers);
  }
  if (checked.error) {
    return jsonResponse({ ok: false, error: checked.error }, 400, headers);
  }

  const { data } = checked;

  if (env.TURNSTILE_SECRET_KEY) {
    const expectedHostnames = parseCsvSet(
      env.TURNSTILE_HOSTNAMES || 'philo.page,www.philo.page'
    );
    const expectedAction = env.TURNSTILE_ACTION || 'contribuer';
    let passed = false;
    try {
      passed = await verifyTurnstile({
        token: data.turnstileToken,
        secret: env.TURNSTILE_SECRET_KEY,
        remoteIp: request.headers.get('CF-Connecting-IP') || '',
        expectedHostnames,
        expectedAction,
      });
    } catch {
      passed = false;
    }

    if (!passed) {
      return jsonResponse(
        {
          ok: false,
          error: 'La vérification anti-spam a échoué. Patientez un instant puis réessayez.',
        },
        403,
        headers
      );
    }
  }

  if (!env.GITHUB_TOKEN) {
    return jsonResponse(
      {
        ok: false,
        error:
          "Le relais n'est pas encore connecté à GitHub. Utilisez le bouton de secours ci-dessous.",
      },
      503,
      headers
    );
  }

  const repo = env.GITHUB_REPO || 'auxtempspossibles/philo.page';
  const issueLabel = env.ISSUE_LABEL || 'proposition-lecteur';
  const { title, body } = formatIssue(data);

  const ghRes = await fetch(`https://api.github.com/repos/${repo}/issues`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${env.GITHUB_TOKEN}`,
      Accept: 'application/vnd.github+json',
      'X-GitHub-Api-Version': '2022-11-28',
      'User-Agent': 'philo-page-contrib-worker',
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      title,
      body,
      labels: issueLabel ? [issueLabel] : [],
    }),
  });

  if (!ghRes.ok) {
    return jsonResponse(
      {
        ok: false,
        error:
          "Impossible d'enregistrer votre proposition pour le moment. Vous pouvez réessayer ou utiliser le lien GitHub.",
      },
      502,
      headers
    );
  }

  const issue = await ghRes.json();
  return jsonResponse(
    {
      ok: true,
      issueNumber: issue.number,
      issueUrl: issue.html_url,
    },
    201,
    headers
  );
}

export default {
  fetch(request, env) {
    return handleRequest(request, env);
  },
};
