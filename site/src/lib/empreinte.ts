import { CATEGORY_BY_KEY, type CategoryKey, type VaultData, type VaultEntry } from './vault';

export type ScoringFamily = 'penseurs' | 'concepts' | 'oeuvres' | 'periodes' | 'disciplines';

export interface ScoreBreakdown {
  /** Liens entrants directs depuis le coffre (toutes fiches) */
  backlinks: number;
  /** Liens entrants depuis des penseurs */
  peerBacklinks: number;
  /** Mentions textuelles dans d'autres fiches (noms ou titres en italique) */
  mentions: number;
  /** Concepts liés (entrants ou sortants) */
  concepts: number;
  /** Disciplines reliées (entrantes ou sortantes) */
  disciplines: number;
  /** Œuvres reliées (entrantes ou sortantes) */
  works: number;
  /** Époques distinctes couvertes par le réseau (0 à 7) */
  epochs: number;
  /** Portée indirecte à 2 sauts (penseurs qui citent ceux qui citent cette fiche) */
  hop2: number;
  /** Empreinte de l'auteur principal (œuvres uniquement, 0-100) */
  authorScore?: number;
}

export interface FootprintEntry {
  slug: string;
  url: string;
  title: string;
  category: CategoryKey;
  categoryLabel: string;
  family: ScoringFamily;
  familyLabel: string;
  /** Score calibré sur 100 (plafonné à 98 pour le sommet de famille) */
  score: number;
  /** Score brut avant étalonnage de famille (0-100) */
  rawScore: number;
  /** Rang dans sa famille (1 = plus forte empreinte) */
  familyRank: number;
  /** Rang global toutes fiches confondues */
  globalRank: number;
  verificationStatus: VaultEntry['verificationStatus'];
  lineCount: number;
  breakdown: ScoreBreakdown;
}

export interface FootprintSummary {
  family: ScoringFamily;
  label: string;
  count: number;
  median: number;
  topEntry: {
    title: string;
    slug: string;
    url: string;
    score: number;
  } | null;
}

export interface FootprintReport {
  version: string;
  method: string;
  generatedAt: string;
  totalEntries: number;
  summaries: FootprintSummary[];
  entries: FootprintEntry[];
  bySlug: Record<string, FootprintEntry>;
}

const FAMILY_LABELS: Record<ScoringFamily, string> = {
  penseurs: 'Penseurs',
  concepts: 'Concepts',
  oeuvres: 'Œuvres',
  periodes: 'Périodes & Courants',
  disciplines: 'Disciplines',
};

const AMBIGUOUS_SURNAMES = new Set([
  'alain', 'james', 'paul', 'jean', 'pierre', 'thomas', 'martin', 'simon', 'david',
  'louis', 'henri', 'marc', 'adam', 'john', 'karl', 'max', 'marie', 'charles',
  'robert', 'george', 'william', 'richard', 'michael', 'joseph', 'daniel', 'peter',
  'grand', 'jeune', 'ancien', 'saint', 'maitre', 'sage', 'noir', 'blanc', 'vert',
  'ephese', 'hippone', 'kition', 'samos', 'milet', 'abdere', 'elee', 'sinope',
  'cyrene', 'stagire', 'alexandrie', 'rome', 'paris', 'athenes', 'padoue', 'geneve',
  'rotterdam', 'cues', 'ramee', 'boetie', 'tzu', 'zi', 'ibn', 'ben', 'abu', 'al',
]);

function stripAccents(str: string): string {
  return str.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}

function escapeRegex(str: string): string {
  return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function normLog(val: number, maxVal: number): number {
  if (maxVal <= 0 || val <= 0) return 0;
  return Math.log1p(val) / Math.log1p(maxVal);
}

function normLin(val: number, maxVal: number): number {
  if (maxVal <= 0 || val <= 0) return 0;
  return val / maxVal;
}

function isThinkerEntry(e: VaultEntry): boolean {
  if (e.category === 'philosophes' || e.category === 'contemporains') return true;
  if (e.category === 'traditions' && !e.slug.endsWith('/periode')) return true;
  return false;
}

function familyOf(e: VaultEntry): ScoringFamily {
  if (isThinkerEntry(e)) return 'penseurs';
  if (e.category === 'concepts') return 'concepts';
  if (e.category === 'oeuvres') return 'oeuvres';
  if (e.category === 'disciplines') return 'disciplines';
  return 'periodes';
}

function extractEpoch(slug: string): string | null {
  const m = slug.match(/^(0[1-7]_[^/]+)\//);
  return m ? m[1] : null;
}

function buildThinkerRegex(entry: VaultEntry): RegExp | null {
  const cleanTitle = stripAccents(entry.title.split(/\s*[—–(]/)[0].trim());
  const stem = stripAccents((entry.slug.split('/').pop() || '').replace(/_/g, ' ').trim());
  const candidates = new Set<string>();

  if (cleanTitle.length >= 4) candidates.add(cleanTitle);
  if (stem.length >= 4 && !AMBIGUOUS_SURNAMES.has(stem.toLowerCase())) {
    candidates.add(stem);
  }

  // Handle "Héraclite d'Éphèse", "Thomas d'Aquin", "Karl Marx", etc.
  const titleWords = cleanTitle.split(/\s+/).filter(Boolean);
  if (titleWords.length >= 2) {
    const last = titleWords[titleWords.length - 1].replace(/^(?:d'|l'|de|du)/i, '');
    if (last.length >= 4 && !AMBIGUOUS_SURNAMES.has(last.toLowerCase())) {
      candidates.add(last);
    }
    // For "X d'Y" or "X de Y" (e.g. Héraclite d'Éphèse, Augustin d'Hippone)
    if (/^(?:d'|de|du)$/i.test(titleWords[1]) || titleWords[1].toLowerCase().startsWith("d'")) {
      const first = titleWords[0];
      if (first.length >= 6 && !AMBIGUOUS_SURNAMES.has(first.toLowerCase())) {
        candidates.add(first);
      }
    }
  }

  const ordered = Array.from(candidates)
    .filter((c) => c.length >= 4)
    .sort((a, b) => b.length - a.length);

  if (ordered.length === 0) return null;
  const alt = ordered.map(escapeRegex).join('|');
  // Case-sensitive on accent-stripped text so "Kant", "Hume", "Comte", "Locke" match proper names
  return new RegExp(`(?<![A-Za-z])(?:${alt})(?![A-Za-z])`);
}

function buildWorkItalicRegex(entry: VaultEntry): RegExp | null {
  const cleanTitle = stripAccents(entry.title.split(/\s*[—–(]/)[0].trim());
  const candidates = new Set<string>();

  if (cleanTitle.length >= 5) candidates.add(cleanTitle);
  const noArticle = cleanTitle
    .replace(/^(?:La |Le |Les |L'|L’|Du |De la |De l'|De l’|Des |The |On )/i, '')
    .trim();
  if (noArticle.length >= 6 && /^[A-Z]/.test(noArticle)) {
    candidates.add(noArticle);
  }

  const ordered = Array.from(candidates).sort((a, b) => b.length - a.length);
  if (ordered.length === 0) return null;
  const alt = ordered.map(escapeRegex).join('|');
  // Case-sensitive match inside extracted italic spans so "*Physique*" matches but "*physique*" does not
  return new RegExp(`(?<![A-Za-z])(?:${alt})(?![A-Za-z])`);
}

function extractItalicSpans(rawMarkdown: string): string {
  // Remove bold (**...**) first so single *...* reliably captures italics
  const withoutBold = rawMarkdown.replace(/\*\*[^*\n]+\*\*/g, ' ');
  const spans: string[] = [];
  const re = /\*([^*\n]{3,100})\*/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(withoutBold)) !== null) {
    spans.push(m[1]);
  }
  return stripAccents(spans.join(' | '));
}

function round1(n: number): number {
  return Math.round(n * 10) / 10;
}

function median(values: number[]): number {
  if (values.length === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 === 0
    ? round1((sorted[mid - 1] + sorted[mid]) / 2)
    : round1(sorted[mid]);
}

let cachedReport: FootprintReport | null = null;

export function computeFootprint(vault: VaultData): FootprintReport {
  if (cachedReport && cachedReport.totalEntries === vault.entries.length) {
    return cachedReport;
  }

  const entries = vault.entries;
  const bySlug = vault.bySlug;

  // Pre-normalize text and italic spans once per entry
  const normText = new Map<string, string>();
  const normItalics = new Map<string, string>();
  for (const e of entries) {
    normText.set(e.slug, stripAccents(e.rawMarkdown));
    normItalics.set(e.slug, extractItalicSpans(e.rawMarkdown));
  }

  const thinkers = entries.filter(isThinkerEntry);
  const thinkerSlugs = new Set(thinkers.map((t) => t.slug));
  const concepts = entries.filter((e) => e.category === 'concepts');
  const works = entries.filter((e) => e.category === 'oeuvres');
  const disciplines = entries.filter((e) => e.category === 'disciplines');
  const periods = entries.filter((e) => familyOf(e) === 'periodes');

  // Map each thinker to its epoch(s) via connected 01_..07_ nodes
  const thinkerEpochs = new Map<string, Set<string>>();
  for (const t of thinkers) {
    const eps = new Set<string>();
    for (const s of [...t.outgoingSlugs, ...t.backlinkSlugs]) {
      const ep = extractEpoch(s);
      if (ep) eps.add(ep);
    }
    thinkerEpochs.set(t.slug, eps);
  }

  // ---------------------------------------------------------------------------
  // 1. PENSEURS
  // ---------------------------------------------------------------------------
  const thinkerRaw = new Map<string, { raw: number; breakdown: ScoreBreakdown }>();
  const thinkerStats = new Map<string, ScoreBreakdown>();

  for (const t of thinkers) {
    const re = buildThinkerRegex(t);
    const mentionSlugs = new Set<string>();
    const peerMentionSlugs = new Set<string>();
    if (re) {
      for (const other of entries) {
        if (other.slug === t.slug) continue;
        if (re.test(normText.get(other.slug) || '')) {
          mentionSlugs.add(other.slug);
          if (thinkerSlugs.has(other.slug)) peerMentionSlugs.add(other.slug);
        }
      }
    }

    const peerBacklinks = new Set(t.backlinkSlugs.filter((s) => thinkerSlugs.has(s)));
    const allPeerCiters = new Set([...peerBacklinks, ...peerMentionSlugs]);
    const connected = new Set([...t.backlinkSlugs, ...t.outgoingSlugs]);

    const conceptCount = Array.from(connected).filter((s) => s.startsWith('E_Concepts/')).length;
    const discCount = Array.from(connected).filter((s) => s.startsWith('B_Disciplines/')).length;
    const workCount = Array.from(connected).filter((s) => s.startsWith('D_Oeuvres/')).length;

    const reachedEpochs = new Set<string>();
    for (const p of allPeerCiters) {
      for (const ep of thinkerEpochs.get(p) || []) reachedEpochs.add(ep);
    }
    for (const s of [...t.backlinkSlugs, ...mentionSlugs]) {
      const ep = extractEpoch(s);
      if (ep) reachedEpochs.add(ep);
    }

    const hop2 = new Set<string>();
    for (const p of allPeerCiters) {
      const peerEntry = bySlug.get(p);
      if (!peerEntry) continue;
      for (const s of peerEntry.backlinkSlugs) {
        if (thinkerSlugs.has(s) && s !== t.slug) hop2.add(s);
      }
    }

    thinkerStats.set(t.slug, {
      backlinks: t.backlinkSlugs.length,
      peerBacklinks: peerBacklinks.size,
      mentions: mentionSlugs.size,
      concepts: conceptCount,
      disciplines: discCount,
      works: workCount,
      epochs: reachedEpochs.size,
      hop2: hop2.size,
    });
  }

  const tMax = {
    peerBacklinks: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.peerBacklinks)),
    mentions: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.mentions)),
    concepts: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.concepts)),
    disciplines: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.disciplines)),
    epochs: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.epochs)),
    hop2: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.hop2)),
    works: Math.max(1, ...Array.from(thinkerStats.values()).map((s) => s.works)),
  };

  for (const t of thinkers) {
    const s = thinkerStats.get(t.slug)!;
    const raw =
      25 * normLog(s.peerBacklinks, tMax.peerBacklinks) +
      15 * normLog(s.mentions, tMax.mentions) +
      20 * normLog(s.concepts, tMax.concepts) +
      15 * normLin(s.disciplines, tMax.disciplines) +
      10 * normLin(s.epochs, tMax.epochs) +
      10 * normLog(s.hop2, tMax.hop2) +
      5 * normLog(s.works, tMax.works);
    thinkerRaw.set(t.slug, { raw, breakdown: s });
  }

  const maxThinkerRaw = Math.max(1, ...Array.from(thinkerRaw.values()).map((x) => x.raw));
  const thinkerCalibrated = new Map<string, number>();
  for (const [slug, val] of thinkerRaw) {
    thinkerCalibrated.set(slug, round1(Math.min(98, (val.raw / maxThinkerRaw) * 98)));
  }

  // ---------------------------------------------------------------------------
  // 2. CONCEPTS
  // ---------------------------------------------------------------------------
  const conceptStats = new Map<string, ScoreBreakdown & { weightedThinkers: number }>();
  for (const c of concepts) {
    const connected = new Set([...c.backlinkSlugs, ...c.outgoingSlugs]);
    const linkedThinkers = Array.from(connected).filter((s) => thinkerSlugs.has(s));
    const weightedThinkers = linkedThinkers.reduce(
      (acc, slug) => acc + (thinkerCalibrated.get(slug) || 20) / 100,
      0
    );
    const linkedWorks = Array.from(connected).filter((s) => s.startsWith('D_Oeuvres/'));
    const linkedDiscs = Array.from(connected).filter((s) => s.startsWith('B_Disciplines/'));
    const linkedConcepts = Array.from(connected).filter(
      (s) => s.startsWith('E_Concepts/') && s !== c.slug
    );

    const epochs = new Set<string>();
    for (const ts of linkedThinkers) {
      for (const ep of thinkerEpochs.get(ts) || []) epochs.add(ep);
    }
    for (const s of connected) {
      const ep = extractEpoch(s);
      if (ep) epochs.add(ep);
    }

    conceptStats.set(c.slug, {
      backlinks: c.backlinkSlugs.length,
      peerBacklinks: linkedThinkers.length,
      mentions: 0,
      concepts: linkedConcepts.length,
      disciplines: linkedDiscs.length,
      works: linkedWorks.length,
      epochs: epochs.size,
      hop2: 0,
      weightedThinkers,
    });
  }

  const cMax = {
    weightedThinkers: Math.max(1, ...Array.from(conceptStats.values()).map((s) => s.weightedThinkers)),
    works: Math.max(1, ...Array.from(conceptStats.values()).map((s) => s.works)),
    epochs: Math.max(1, ...Array.from(conceptStats.values()).map((s) => s.epochs)),
    concepts: Math.max(1, ...Array.from(conceptStats.values()).map((s) => s.concepts)),
    disciplines: Math.max(1, ...Array.from(conceptStats.values()).map((s) => s.disciplines)),
  };

  const conceptRaw = new Map<string, { raw: number; breakdown: ScoreBreakdown }>();
  for (const c of concepts) {
    const s = conceptStats.get(c.slug)!;
    const raw =
      40 * normLog(s.weightedThinkers, cMax.weightedThinkers) +
      20 * normLog(s.works, cMax.works) +
      15 * normLin(s.epochs, cMax.epochs) +
      15 * normLog(s.concepts, cMax.concepts) +
      10 * normLin(s.disciplines, cMax.disciplines);
    conceptRaw.set(c.slug, {
      raw,
      breakdown: {
        backlinks: s.backlinks,
        peerBacklinks: s.peerBacklinks,
        mentions: s.mentions,
        concepts: s.concepts,
        disciplines: s.disciplines,
        works: s.works,
        epochs: s.epochs,
        hop2: s.hop2,
      },
    });
  }

  // ---------------------------------------------------------------------------
  // 3. ŒUVRES
  // ---------------------------------------------------------------------------
  const workStats = new Map<string, ScoreBreakdown & { citers: number }>();
  for (const w of works) {
    const connected = new Set([...w.backlinkSlugs, ...w.outgoingSlugs]);
    const linkedThinkers = Array.from(connected).filter((s) => thinkerSlugs.has(s));
    const linkedConcepts = Array.from(connected).filter((s) => s.startsWith('E_Concepts/'));
    const linkedDiscs = Array.from(connected).filter((s) => s.startsWith('B_Disciplines/'));
    const linkedWorks = Array.from(connected).filter(
      (s) => s.startsWith('D_Oeuvres/') && s !== w.slug
    );

    const re = buildWorkItalicRegex(w);
    const italicMentions = new Set<string>();
    if (re) {
      for (const other of entries) {
        if (other.slug === w.slug) continue;
        if (re.test(normItalics.get(other.slug) || '')) {
          italicMentions.add(other.slug);
        }
      }
    }

    const allCiters = new Set([...w.backlinkSlugs, ...italicMentions]);
    const epochs = new Set<string>();
    for (const s of [...linkedThinkers, ...allCiters]) {
      for (const ep of thinkerEpochs.get(s) || []) epochs.add(ep);
      const ep = extractEpoch(s);
      if (ep) epochs.add(ep);
    }

    // Identify primary author from folder suffix match, fallback to top linked thinker
    const folderLower = stripAccents(w.slug.split('/')[1] || '').toLowerCase();
    const matchedAuthors = linkedThinkers.filter((ts) => {
      const stem = stripAccents(ts.split('/').pop() || '').toLowerCase();
      const parts = stem.split('_').filter((p) => p.length >= 4);
      return parts.some((p) => folderLower.includes(p));
    });
    const authorScore =
      matchedAuthors.length > 0
        ? Math.max(...matchedAuthors.map((a) => thinkerCalibrated.get(a) || 0))
        : linkedThinkers.length > 0
        ? Math.max(...linkedThinkers.map((a) => thinkerCalibrated.get(a) || 0)) * 0.7
        : 0;

    workStats.set(w.slug, {
      backlinks: w.backlinkSlugs.length,
      peerBacklinks: linkedThinkers.length,
      mentions: italicMentions.size,
      concepts: linkedConcepts.length,
      disciplines: linkedDiscs.length,
      works: linkedWorks.length,
      epochs: epochs.size,
      hop2: 0,
      authorScore: round1(authorScore),
      citers: allCiters.size,
    });
  }

  const wMax = {
    citers: Math.max(1, ...Array.from(workStats.values()).map((s) => s.citers)),
    peerBacklinks: Math.max(1, ...Array.from(workStats.values()).map((s) => s.peerBacklinks)),
    concepts: Math.max(1, ...Array.from(workStats.values()).map((s) => s.concepts)),
    epochs: Math.max(1, ...Array.from(workStats.values()).map((s) => s.epochs)),
    authorScore: Math.max(1, ...Array.from(workStats.values()).map((s) => s.authorScore || 0)),
  };

  const workRaw = new Map<string, { raw: number; breakdown: ScoreBreakdown }>();
  for (const w of works) {
    const s = workStats.get(w.slug)!;
    const raw =
      30 * normLog(s.citers, wMax.citers) +
      20 * normLog(s.peerBacklinks, wMax.peerBacklinks) +
      20 * normLog(s.concepts, wMax.concepts) +
      15 * normLin(s.epochs, wMax.epochs) +
      15 * normLin(s.authorScore || 0, wMax.authorScore);
    workRaw.set(w.slug, {
      raw,
      breakdown: {
        backlinks: s.backlinks,
        peerBacklinks: s.peerBacklinks,
        mentions: s.mentions,
        concepts: s.concepts,
        disciplines: s.disciplines,
        works: s.works,
        epochs: s.epochs,
        hop2: s.hop2,
        authorScore: s.authorScore,
      },
    });
  }

  // ---------------------------------------------------------------------------
  // 4. DISCIPLINES & 5. PÉRIODES / COURANTS
  // ---------------------------------------------------------------------------
  function scoreHubFamily(group: VaultEntry[]): Map<string, { raw: number; breakdown: ScoreBreakdown }> {
    const stats = new Map<string, ScoreBreakdown>();
    for (const e of group) {
      const connected = new Set([...e.backlinkSlugs, ...e.outgoingSlugs]);
      const linkedThinkers = Array.from(connected).filter((s) => thinkerSlugs.has(s));
      const linkedConcepts = Array.from(connected).filter((s) => s.startsWith('E_Concepts/'));
      const linkedWorks = Array.from(connected).filter((s) => s.startsWith('D_Oeuvres/'));
      const linkedDiscs = Array.from(connected).filter(
        (s) => s.startsWith('B_Disciplines/') && s !== e.slug
      );
      const epochs = new Set<string>();
      for (const ts of linkedThinkers) {
        for (const ep of thinkerEpochs.get(ts) || []) epochs.add(ep);
      }
      const ownEp = extractEpoch(e.slug);
      if (ownEp) epochs.add(ownEp);

      stats.set(e.slug, {
        backlinks: e.backlinkSlugs.length,
        peerBacklinks: linkedThinkers.length,
        mentions: 0,
        concepts: linkedConcepts.length,
        disciplines: linkedDiscs.length,
        works: linkedWorks.length,
        epochs: epochs.size,
        hop2: 0,
      });
    }

    const mx = {
      peerBacklinks: Math.max(1, ...Array.from(stats.values()).map((s) => s.peerBacklinks)),
      concepts: Math.max(1, ...Array.from(stats.values()).map((s) => s.concepts)),
      works: Math.max(1, ...Array.from(stats.values()).map((s) => s.works)),
      backlinks: Math.max(1, ...Array.from(stats.values()).map((s) => s.backlinks)),
      epochs: Math.max(1, ...Array.from(stats.values()).map((s) => s.epochs)),
    };

    const out = new Map<string, { raw: number; breakdown: ScoreBreakdown }>();
    for (const e of group) {
      const s = stats.get(e.slug)!;
      const raw =
        35 * normLog(s.peerBacklinks, mx.peerBacklinks) +
        25 * normLog(s.concepts, mx.concepts) +
        20 * normLog(s.works, mx.works) +
        10 * normLog(s.backlinks, mx.backlinks) +
        10 * normLin(s.epochs, mx.epochs);
      out.set(e.slug, { raw, breakdown: s });
    }
    return out;
  }

  const discRaw = scoreHubFamily(disciplines);
  const periodRaw = scoreHubFamily(periods);

  // ---------------------------------------------------------------------------
  // Assemblage, étalonnage par famille (sommet = 98) et classements
  // ---------------------------------------------------------------------------
  const rawMapByFamily: Record<ScoringFamily, Map<string, { raw: number; breakdown: ScoreBreakdown }>> = {
    penseurs: thinkerRaw,
    concepts: conceptRaw,
    oeuvres: workRaw,
    disciplines: discRaw,
    periodes: periodRaw,
  };

  const allFootprint: FootprintEntry[] = [];
  const summaries: FootprintSummary[] = [];

  for (const family of ['penseurs', 'concepts', 'oeuvres', 'disciplines', 'periodes'] as ScoringFamily[]) {
    const map = rawMapByFamily[family];
    const maxRaw = Math.max(1, ...Array.from(map.values()).map((x) => x.raw));

    const familyItems: FootprintEntry[] = [];
    for (const [slug, { raw, breakdown }] of map) {
      const entry = bySlug.get(slug)!;
      const score = raw > 0 ? round1(Math.min(98, (raw / maxRaw) * 98)) : 0;
      familyItems.push({
        slug: entry.slug,
        url: entry.url,
        title: entry.title,
        category: entry.category,
        categoryLabel: CATEGORY_BY_KEY[entry.category].shortLabel,
        family,
        familyLabel: FAMILY_LABELS[family],
        score,
        rawScore: round1(raw),
        familyRank: 0,
        globalRank: 0,
        verificationStatus: entry.verificationStatus,
        lineCount: entry.lineCount,
        breakdown,
      });
    }

    familyItems.sort(
      (a, b) =>
        b.score - a.score ||
        b.rawScore - a.rawScore ||
        b.breakdown.backlinks - a.breakdown.backlinks ||
        a.title.localeCompare(b.title, 'fr')
    );

    familyItems.forEach((item, idx) => {
      item.familyRank = idx + 1;
    });

    const top = familyItems[0] || null;
    summaries.push({
      family,
      label: FAMILY_LABELS[family],
      count: familyItems.length,
      median: median(familyItems.map((i) => i.score)),
      topEntry: top
        ? { title: top.title, slug: top.slug, url: top.url, score: top.score }
        : null,
    });

    allFootprint.push(...familyItems);
  }

  allFootprint.sort(
    (a, b) =>
      b.score - a.score ||
      b.breakdown.backlinks - a.breakdown.backlinks ||
      a.title.localeCompare(b.title, 'fr')
  );

  const reportBySlug: Record<string, FootprintEntry> = {};
  allFootprint.forEach((item, idx) => {
    item.globalRank = idx + 1;
    reportBySlug[item.slug] = item;
  });

  cachedReport = {
    version: '1.0',
    method: 'Endogène multi-axes sur le graphe du coffre Philo (normalisation logarithmique + étalonnage par famille sur 98)',
    generatedAt: new Date().toISOString(),
    totalEntries: allFootprint.length,
    summaries,
    entries: allFootprint,
    bySlug: reportBySlug,
  };

  return cachedReport;
}
