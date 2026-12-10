/**
 * Relais Cloudflare Worker pour le formulaire de contribution de philo.page.
 * Reçoit les propositions depuis https://philo.page/contribuer/, vérifie CORS,
 * honeypot et Cloudflare Turnstile, puis ouvre une Issue sur GitHub.
 *
 * Authentification GitHub (par ordre de priorité) :
 *   1. GitHub App (recommandé — publie en tant que `philo-page-contrib[bot]`) :
 *        - GITHUB_APP_ID           (variable texte)
 *        - GITHUB_INSTALLATION_ID  (variable texte)
 *        - GITHUB_APP_PRIVATE_KEY  (secret PEM PKCS#1 ou PKCS#8)
 *   2. Fallback PAT :
 *        - GITHUB_TOKEN            (secret Fine-Grained PAT)
 *
 * Secret anti-spam :
 *   - TURNSTILE_SECRET_KEY         (secret Cloudflare Turnstile)
 */

const MAX_BODY_BYTES = 32 * 1024;
const MAX_DETAILS_CHARS = 8000;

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

function base64UrlEncodeBytes(bytes) {
  let binary = '';
  for (let i = 0; i < bytes.length; i++) {
    binary += String.fromCharCode(bytes[i]);
  }
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function base64UrlEncodeJson(obj) {
  const bytes = new TextEncoder().encode(JSON.stringify(obj));
  return base64UrlEncodeBytes(bytes);
}

function encodeDerLength(len) {
  if (len < 128) return new Uint8Array([len]);
  const octets = [];
  let n = len;
  while (n > 0) {
    octets.unshift(n & 0xff);
    n >>= 8;
  }
  return new Uint8Array([0x80 | octets.length, ...octets]);
}

function concatBytes(...arrays) {
  const total = arrays.reduce((sum, a) => sum + a.length, 0);
  const out = new Uint8Array(total);
  let offset = 0;
  for (const arr of arrays) {
    out.set(arr, offset);
    offset += arr.length;
  }
  return out;
}

function wrapPkcs1InPkcs8(pkcs1Bytes) {
  const version = new Uint8Array([0x02, 0x01, 0x00]);
  const rsaOid = new Uint8Array([
    0x30, 0x0d,
    0x06, 0x09, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 0x01, 0x01, 0x01,
    0x05, 0x00,
  ]);
  const octetString = concatBytes(
    new Uint8Array([0x04]),
    encodeDerLength(pkcs1Bytes.length),
    pkcs1Bytes
  );
  const inner = concatBytes(version, rsaOid, octetString);
  return concatBytes(new Uint8Array([0x30]), encodeDerLength(inner.length), inner);
}

export function pemToPkcs8Bytes(pem) {
  const normalized = String(pem || '').replace(/\\n/g, '\n').trim();
  const headerLine = normalized.split('\n')[0] || '';
  const isPkcs1 = headerLine.includes('RSA') && headerLine.includes('KEY');
  const b64 = normalized
    .replace(/-----BEGIN [^-]+-----/g, '')
    .replace(/-----END [^-]+-----/g, '')
    .replace(/\s+/g, '');
  const binary = atob(b64);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) {
    bytes[i] = binary.charCodeAt(i);
  }
  return isPkcs1 ? wrapPkcs1InPkcs8(bytes) : bytes;
}

export async function createGitHubAppJwt(appId, privateKeyPem, nowSeconds = Math.floor(Date.now() / 1000)) {
  const pkcs8 = pemToPkcs8Bytes(privateKeyPem);
  const cryptoKey = await crypto.subtle.importKey(
    'pkcs8',
    pkcs8,
    { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' },
    false,
    ['sign']
  );

  const header = base64UrlEncodeJson({ alg: 'RS256', typ: 'JWT' });
  const payload = base64UrlEncodeJson({
    iat: nowSeconds - 60,
    exp: nowSeconds + 540,
    iss: String(appId),
  });
  const signingInput = `${header}.${payload}`;
  const sigBuf = await crypto.subtle.sign(
    'RSASSA-PKCS1-v1_5',
    cryptoKey,
    new TextEncoder().encode(signingInput)
  );
  const signature = base64UrlEncodeBytes(new Uint8Array(sigBuf));
  return `${signingInput}.${signature}`;
}

function getAuthMode(env) {
  if (env.GITHUB_APP_ID && env.GITHUB_INSTALLATION_ID && env.GITHUB_APP_PRIVATE_KEY) {
    return 'github-app';
  }
  if (env.GITHUB_TOKEN) {
    return 'token';
  }
  return 'none';
}

async function resolveGitHubAccessToken(env) {
  if (env.GITHUB_APP_ID && env.GITHUB_INSTALLATION_ID && env.GITHUB_APP_PRIVATE_KEY) {
    const jwt = await createGitHubAppJwt(env.GITHUB_APP_ID, env.GITHUB_APP_PRIVATE_KEY);
    const res = await fetch(
      `https://api.github.com/app/installations/${env.GITHUB_INSTALLATION_ID}/access_tokens`,
      {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${jwt}`,
          Accept: 'application/vnd.github+json',
          'X-GitHub-Api-Version': '2022-11-28',
          'User-Agent': 'philo-page-contrib-worker',
        },
      }
    );
    if (!res.ok) {
      throw new Error(`GitHub App token exchange failed (${res.status})`);
    }
    const data = await res.json();
    if (!data.token) {
      throw new Error('GitHub App token missing in response');
    }
    return data.token;
  }

  return env.GITHUB_TOKEN || '';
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

  const details = cleanMultiLine(raw.details, MAX_DETAILS_CHARS);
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
    const authMode = getAuthMode(env);
    return jsonResponse(
      {
        ok: true,
        service: 'philo-page-contrib',
        ready: authMode !== 'none',
        authMode,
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

  if (getAuthMode(env) === 'none') {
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

  let ghAccessToken;
  try {
    ghAccessToken = await resolveGitHubAccessToken(env);
  } catch {
    return jsonResponse(
      {
        ok: false,
        error:
          "Impossible de s'authentifier auprès de GitHub pour le moment. Utilisez le lien de secours.",
      },
      502,
      headers
    );
  }

  const repo = env.GITHUB_REPO || 'auxtempspossibles/philo.page';
  const issueLabel = env.ISSUE_LABEL || 'proposition-lecteur';
  const { title, body } = formatIssue(data);

  const ghRes = await fetch(`https://api.github.com/repos/${repo}/issues`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${ghAccessToken}`,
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
