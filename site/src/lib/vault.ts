import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { marked, Renderer } from 'marked';

export type CategoryKey =
  | 'philosophes'
  | 'oeuvres'
  | 'concepts'
  | 'periodes'
  | 'disciplines'
  | 'traditions'
  | 'contemporains';

export interface CategoryMeta {
  key: CategoryKey;
  label: string;
  shortLabel: string;
  description: string;
  accent: string;
  roots: string[];
}

export const CATEGORIES: CategoryMeta[] = [
  {
    key: 'philosophes',
    label: 'Penseurs & Philosophes',
    shortLabel: 'Penseurs',
    description: 'Biographies, thèses centrales, œuvres, influences et postérité de l’Antiquité au XXᵉ siècle.',
    accent: '#8c3b2b',
    roots: ['C_Philosophes'],
  },
  {
    key: 'oeuvres',
    label: 'Œuvres fondatrices',
    shortLabel: 'Œuvres',
    description: 'Analyses détaillées de textes majeurs avec structure, concepts et citations collationnées.',
    accent: '#2c5282',
    roots: ['D_Oeuvres'],
  },
  {
    key: 'concepts',
    label: 'Concepts clés',
    shortLabel: 'Concepts',
    description: 'Notions fondamentales de la philosophie, leurs définitions, débats et lignées historiques.',
    accent: '#2f6f4e',
    roots: ['E_Concepts'],
  },
  {
    key: 'periodes',
    label: 'Périodes & Courants',
    shortLabel: 'Périodes',
    description: 'Synthèses historiques et écoles de pensée, de la Grèce antique à la pensée contemporaine.',
    accent: '#744210',
    roots: [
      '01_Antiquite',
      '02_Moyen_Age',
      '03_Renaissance',
      '04_Modernite',
      '05_XIXe_Siecle',
      '06_Xxe_Siecle',
      '07_Contemporain',
    ],
  },
  {
    key: 'disciplines',
    label: 'Disciplines',
    shortLabel: 'Disciplines',
    description: 'Les grandes branches de la philosophie : éthique, métaphysique, épistémologie, logique, esthétique…',
    accent: '#553c9a',
    roots: ['B_Disciplines'],
  },
  {
    key: 'traditions',
    label: 'Traditions du monde',
    shortLabel: 'Traditions',
    description: 'Philosophies indienne, chinoise, islamique, hébraïque, japonaise, africaine et précolombienne.',
    accent: '#975a16',
    roots: ['A_Grege_Traditions'],
  },
  {
    key: 'contemporains',
    label: 'Auteurs contemporains',
    shortLabel: 'Contemporains',
    description: 'Penseurs et théoriciens contemporains prolongeant les grands débats philosophiques.',
    accent: '#285e61',
    roots: ['F_Auteurs_Contemporains'],
  },
];

export const CATEGORY_BY_KEY: Record<CategoryKey, CategoryMeta> = Object.fromEntries(
  CATEGORIES.map((c) => [c.key, c])
) as Record<CategoryKey, CategoryMeta>;

const ROOT_TO_CATEGORY: Record<string, CategoryKey> = {};
for (const cat of CATEGORIES) {
  for (const r of cat.roots) {
    ROOT_TO_CATEGORY[r] = cat.key;
  }
}

export const GITHUB_REPO_URL = 'https://github.com/auxtempspossibles/philo.page';

export interface TocItem {
  depth: number;
  text: string;
  id: string;
}

export interface InfoboxItem {
  label: string;
  value: string;
}

export type SourceKind = 'collated' | 'primary' | 'encyclopedia' | 'study' | 'print';

export interface SourceLink {
  url: string;
  /** Libellé d'action du bouton, ex. « Lire sur Wikisource », « Préface · Wikisource ». */
  label: string;
  /** Hôte nettoyé, ex. « fr.wikisource.org ». */
  domain: string;
  /** Plateforme éditoriale, ex. « Wikisource », « SEP », « Perseus ». */
  platform: string;
  isAuthoritative: boolean;
}

export interface SourceItem {
  kind: SourceKind;
  kindLabel: string;
  citationHtml: string;
  noteHtml?: string;
  links: SourceLink[];
}

export interface CollationSourceFile {
  /** Chemin versionné, ex. « .collation/schelling_organon_1800.txt ». */
  path: string;
  /** Édition de référence, issue de `.collation/SOURCES.json`. */
  edition: string;
  githubUrl: string;
}

export interface VaultEntry {
  slug: string;
  publicSlug: string;
  url: string;
  relPath: string;
  rootFolder: string;
  category: CategoryKey;
  title: string;
  chapeau: string;
  excerpt: string;
  rawMarkdown: string;
  html: string;
  toc: TocItem[];
  infobox: InfoboxItem[];
  lineCount: number;
  wordCount: number;
  outgoingSlugs: string[];
  backlinkSlugs: string[];
  verificationStatus: 'collated' | 'verified' | 'standard';
  verificationLabel: string;
  githubUrl: string;
  sources: SourceItem[];
  sourceUrlCount: number;
  collationFiles: CollationSourceFile[];
  factCheckNote: string | null;
  draftSourceNote: string | null;
  /** Date ISO (AAAA-MM-JJ) de dernière modification : dernier commit git du fichier, sinon date la plus récente du pied de fiche. */
  modifiedDate: string | null;
  /** Vrai pour les hubs de période (`periode.md`), qui ne sont pas des fiches. */
  isPeriodHub: boolean;
}

export interface VaultData {
  entries: VaultEntry[];
  bySlug: Map<string, VaultEntry>;
  byCategory: Record<CategoryKey, VaultEntry[]>;
  stats: {
    totalEntries: number;
    totalLinks: number;
    philosophersCount: number;
    worksCount: number;
    conceptsCount: number;
    collatedCount: number;
  };
}

function resolveVaultRoot(): string {
  const candidates = [
    path.resolve(process.cwd(), '..'),
    process.cwd(),
  ];
  for (const dir of candidates) {
    if (fs.existsSync(path.join(dir, 'C_Philosophes'))) {
      return dir;
    }
  }
  throw new Error(`Impossible de localiser la racine du coffre Philo depuis ${process.cwd()}`);
}

export function slugifyHeading(text: string): string {
  return text
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/<[^>]+>/g, '')
    .replace(/[^a-z0-9\s-]/g, '')
    .trim()
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-');
}

function slugifySegment(seg: string): string {
  return seg
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

/**
 * Convert an internal Obsidian vault path (e.g. "C_Philosophes/Platon.md",
 * "D_Oeuvres/Giordano_Bruno/Giordano_Bruno.md", "01_Antiquite/periode.md")
 * into a clean, human-readable public URL slug without letter/number prefixes
 * or duplicated folder/file segments.
 */
export function computePublicSlug(relPath: string): string {
  const noExt = relPath.replace(/\.md$/i, '');
  const parts = noExt.split('/');
  const root = parts[0] || '';
  let rest = parts.slice(1);

  // Deduplicate trailing Folder/Folder pattern (e.g. E_Concepts/Etre/Etre -> Etre)
  if (rest.length >= 2 && rest[rest.length - 1].toLowerCase() === rest[rest.length - 2].toLowerCase()) {
    rest = rest.slice(0, -1);
  }
  // Drop trailing "periode" filename (e.g. 01_Antiquite/periode -> periodes/antiquite)
  if (rest.length >= 1 && rest[rest.length - 1].toLowerCase() === 'periode') {
    rest = rest.slice(0, -1);
  }

  let prefix: string[];
  if (root === 'C_Philosophes') {
    prefix = ['penseurs'];
  } else if (root === 'F_Auteurs_Contemporains') {
    prefix = ['contemporains'];
  } else if (root === 'D_Oeuvres') {
    prefix = ['oeuvres'];
  } else if (root === 'E_Concepts') {
    prefix = ['concepts'];
  } else if (root === 'B_Disciplines') {
    prefix = ['disciplines'];
  } else if (root === 'A_Grege_Traditions') {
    prefix = ['traditions'];
  } else if (/^\d+_/.test(root)) {
    prefix = ['periodes', root.replace(/^\d+_/, '')];
  } else {
    prefix = [root];
  }

  return [...prefix, ...rest].map(slugifySegment).filter(Boolean).join('/');
}

function capitalizeFirst(str: string): string {
  const s = str.trim();
  if (!s) return '';
  return s.charAt(0).toUpperCase() + s.slice(1);
}

/**
 * Detect whether a Markdown link's visible label is a raw vault path
 * (e.g. "C_Philosophes/", "../C_Philosophes/Thales.md", "../../02_Moyen_Age/periode").
 */
function isRawVaultPathLabel(label: string): boolean {
  const clean = label.replace(/<[^>]+>/g, '').replace(/`/g, '').trim();
  if (!clean) return false;
  if (/^\.\.\//.test(clean)) return true;
  if (/\.md$/i.test(clean)) return true;
  if (/^(?:0[1-7]_|[A-F]_)[A-Za-z_]+(?:\/.*)?$/.test(clean)) return true;
  if (/^[A-Za-z0-9_]+\/$/.test(clean)) return true;
  if (clean === 'periode' || clean === 'periode.md') return true;
  return false;
}

function decodeHtmlEntities(str: string): string {
  return str
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&quot;/g, '"')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&');
}

const BIBLIOGRAPHIC_SOURCES_HEADING =
  /^##\s+(?:Sources|Sources\s+(?:consultées|vérifiées|et\s+traductions|et\s+éditions|de\s+fact-check)|Références)\s*$/i;

/** Lignes de cuisine interne (chemins `.collation/`, commandes) : jamais rendues au public. */
const INTERNAL_SOURCE_LINE = /scripts\/collation\.py|\.collation\/SOURCES\.json/i;

const FOOTER_LINE =
  /^\*(?:Créée?|Enrichie?|Réécrite?|Refondue?|Corrigée\s+et\s+enrichie|Enrichie\s+et\s+rectifiée|Fact-check|Source\s+de\s+première\s+ébau[a-z]+|Mise\s+à\s+jour|Dernière\s+mise\s+à\s+jour)\b[\s\S]*\*$/i;

/** Date ISO valide (AAAA-MM-JJ), sinon null. */
function parseIsoDate(value: string): string | null {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return null;
  const [year, month, day] = value.split('-').map(Number);
  const parsed = new Date(Date.UTC(year, month - 1, day));
  if (
    parsed.getUTCFullYear() !== year ||
    parsed.getUTCMonth() !== month - 1 ||
    parsed.getUTCDate() !== day
  ) {
    return null;
  }
  return value;
}

/**
 * Dernier commit git par fichier Markdown (dates ISO), en un seul appel à git.
 * Le `git log` parcourt l'historique du plus récent au plus ancien : la première
 * occurrence d'un chemin est sa dernière modification. Repli silencieux sur une
 * carte vide si git ou l'historique n'est pas disponible.
 */
function loadGitLastModifiedDates(vaultRoot: string): Map<string, string> {
  const dates = new Map<string, string>();
  try {
    const output = execFileSync(
      'git',
      ['-c', 'core.quotepath=false', 'log', '--format=@@%cs', '--name-only', '--', '*.md'],
      {
        cwd: vaultRoot,
        encoding: 'utf-8',
        maxBuffer: 32 * 1024 * 1024,
        stdio: ['ignore', 'pipe', 'ignore'],
      }
    );
    let currentDate: string | null = null;
    for (const rawLine of output.split(/\r?\n/)) {
      const line = rawLine.trim();
      if (!line) continue;
      if (line.startsWith('@@')) {
        currentDate = parseIsoDate(line.slice(2).trim());
        continue;
      }
      if (!currentDate || !line.endsWith('.md')) continue;
      if (!dates.has(line)) dates.set(line, currentDate);
    }
  } catch {
    /* git indisponible ou dépôt sans historique : repli sur le pied de fiche */
  }
  return dates;
}

/**
 * Date la plus récente trouvée dans les lignes de pied de fiche (`Fact-check`,
 * `Mise à jour`, `Dernière mise à jour`, `Créée`, `Enrichie`, `Refondue`…).
 * Sert de repli quand l'historique git n'est pas accessible au build.
 */
function extractLatestFooterDate(rawMarkdown: string): string | null {
  const labelRe =
    /(?:Créée?|Enrichie?|Réécrite?|Refondue?|Corrigée\s+et\s+enrichie|Enrichie\s+et\s+rectifiée|Mise\s+à\s+jour|Dernière\s+mise\s+à\s+jour|Fact-check)\b[^\d\n]{0,40}?(\d{4}-\d{2}-\d{2})/gi;
  let latest: string | null = null;
  for (const line of rawMarkdown.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed.startsWith('*')) continue;
    labelRe.lastIndex = 0;
    let match: RegExpExecArray | null;
    while ((match = labelRe.exec(trimmed)) !== null) {
      const iso = parseIsoDate(match[1]);
      if (iso && (!latest || iso > latest)) latest = iso;
    }
  }
  return latest;
}

const KIND_LABELS: Record<SourceKind, string> = {
  collated: 'Collationnée',
  primary: 'Source primaire',
  encyclopedia: 'Encyclopédie',
  study: 'Étude',
  print: 'Édition imprimée',
};

interface PlatformMeta {
  platform: string;
  verb: string;
  isAuthoritative: boolean;
}

const PLATFORM_RULES: Array<{ host: RegExp; meta: PlatformMeta }> = [
  { host: /^plato\.stanford\.edu$/, meta: { platform: 'SEP', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^iep\.utm\.edu$/, meta: { platform: 'IEP', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^perseus\.tufts\.edu$/, meta: { platform: 'Perseus', verb: 'Lire sur', isAuthoritative: true } },
  { host: /(^|\.)wikisource\.org$/, meta: { platform: 'Wikisource', verb: 'Lire sur', isAuthoritative: true } },
  { host: /^archive\.org$/, meta: { platform: 'Internet Archive', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^gallica\.bnf\.fr$/, meta: { platform: 'Gallica', verb: 'Lire sur', isAuthoritative: true } },
  { host: /^(?:data|catalogue)\.bnf\.fr$/, meta: { platform: 'BnF', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^remacle\.org$/, meta: { platform: 'Remacle', verb: 'Lire sur', isAuthoritative: true } },
  { host: /^persee\.fr$/, meta: { platform: 'Persée', verb: 'Lire sur', isAuthoritative: true } },
  { host: /^cairn\.info$/, meta: { platform: 'Cairn', verb: 'Consulter sur', isAuthoritative: true } },
  {
    host: /^(?:books|journals)\.openedition\.org$/,
    meta: { platform: 'OpenEdition', verb: 'Lire sur', isAuthoritative: true },
  },
  { host: /^britannica\.com$/, meta: { platform: 'Britannica', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^philpapers\.org$/, meta: { platform: 'PhilPapers', verb: 'Consulter sur', isAuthoritative: true } },
  { host: /^doi\.org$/, meta: { platform: 'DOI', verb: 'Consulter via', isAuthoritative: true } },
  { host: /\.wikipedia\.org$/, meta: { platform: 'Wikipedia', verb: 'Consulter sur', isAuthoritative: false } },
];

function platformForHost(host: string): PlatformMeta {
  for (const rule of PLATFORM_RULES) {
    if (rule.host.test(host)) return rule.meta;
  }
  return { platform: host, verb: 'Consulter sur', isAuthoritative: false };
}

function truncateLabel(text: string, max = 42): string {
  const clean = text.replace(/\s+/g, ' ').trim();
  if (clean.length <= max) return clean;
  const cut = clean.slice(0, max - 1);
  const wordCut = cut.replace(/\s+\S*$/, '');
  return (wordCut.length >= Math.floor(max * 0.55) ? wordCut : cut) + '…';
}

function urlTail(url: string): string {
  try {
    const parsed = new URL(url);
    let seg = parsed.pathname.split('/').filter(Boolean).pop() || parsed.hostname;
    try {
      seg = decodeURIComponent(seg);
    } catch {
      /* segment laissé tel quel */
    }
    return seg.slice(0, 24);
  } catch {
    return url.slice(0, 24);
  }
}

function extractSourceLinkRefs(item: string): Array<{ url: string; text: string }> {
  const found: Array<{ url: string; text: string }> = [];
  const seen = new Set<string>();
  const add = (rawUrl: string, text: string) => {
    const url = rawUrl.replace(/[.,;:!?»”'"]+$/g, '').replace(/\)+$/g, '');
    if (!/^https?:\/\//i.test(url) || seen.has(url)) return;
    seen.add(url);
    found.push({ url, text: text.trim() });
  };

  for (const m of item.matchAll(/\[([^\]]*)\]\(\s*(https?:\/\/[^\s)]+)\s*\)/g)) {
    add(m[2], m[1]);
  }
  const withoutMarkdownLinks = item.replace(/\[([^\]]*)\]\(\s*https?:\/\/[^\s)]+\s*\)/g, '$1');
  for (const m of withoutMarkdownLinks.matchAll(/<?(https?:\/\/[^\s<>]+)>?/g)) {
    add(m[1], '');
  }
  return found;
}

function buildSourceLinks(refs: Array<{ url: string; text: string }>): SourceLink[] {
  const multi = refs.length > 1;
  const labelCounts = new Map<string, number>();

  return refs.map(({ url, text }) => {
    let domain = '';
    try {
      domain = new URL(url).hostname.replace(/^www\./, '');
    } catch {
      domain = url;
    }
    const meta = platformForHost(domain);
    const cleanText = stripMarkdown(text);

    let label: string;
    if (!multi) {
      label = `${meta.verb} ${meta.platform}`;
    } else if (cleanText && cleanText.toLowerCase().includes(meta.platform.toLowerCase())) {
      label = cleanText;
    } else if (cleanText) {
      label = `${cleanText} · ${meta.platform}`;
    } else {
      label = `${meta.verb} ${meta.platform}`;
    }
    label = truncateLabel(label, multi ? 42 : 54);

    const seen = labelCounts.get(label) || 0;
    labelCounts.set(label, seen + 1);
    if (seen > 0) {
      label = truncateLabel(`${meta.platform} · ${urlTail(url)}`, 56);
    }

    return {
      url,
      label,
      domain,
      platform: meta.platform,
      isAuthoritative: meta.isAuthoritative,
    };
  });
}

function classifySourceKind(
  boldLabel: string,
  itemText: string,
  links: SourceLink[],
  collationFiles: CollationSourceFile[]
): SourceKind {
  const bold = boldLabel.toLowerCase();
  if (bold.includes('collationn')) return 'collated';
  if (bold.includes('primaire')) return 'primary';
  if (bold.includes('encyclop')) return 'encyclopedia';
  if (bold.includes('étude') || bold.includes('etude') || bold.includes('secondaire')) return 'study';
  if (bold.includes('imprim') || bold.includes('papier')) {
    return 'print';
  }
  if (links.length === 0) return 'print';
  if (collationFiles.length > 0 && /collationn/i.test(itemText)) return 'collated';

  const platform = links[0].platform;
  if (['Wikisource', 'Perseus', 'Gallica', 'Internet Archive', 'Remacle', 'BnF', 'sacred-texts.com'].includes(platform)) {
    return 'primary';
  }
  if (['SEP', 'IEP', 'Britannica', 'Wikipedia'].includes(platform)) {
    return 'encyclopedia';
  }
  return 'study';
}

function escapeInlineHtml(text: string): string {
  return text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function renderInline(text: string): string {
  return (marked.parseInline(escapeInlineHtml(text), { gfm: true }) as string).trim();
}

/**
 * Split the citation reference from its usage note on the first top-level
 * ` — ` separator, ignoring separators inside Markdown link labels.
 */
function splitCitationNote(body: string): { citation: string; note: string } {
  let depth = 0;
  for (let i = 0; i < body.length - 3; i++) {
    const ch = body[i];
    if (ch === '[') {
      depth++;
      continue;
    }
    if (ch === ']' && depth > 0) {
      depth--;
      continue;
    }
    if (depth === 0 && body.startsWith(' — ', i)) {
      // A dash right after a period belongs to a quoted title (« … science. — Deuxième partie »).
      if (body[i - 1] === '.') continue;
      return {
        citation: body.slice(0, i).trim(),
        note: body.slice(i + 3).trim(),
      };
    }
  }
  return { citation: body.trim(), note: '' };
}

/** The action buttons already expose the URLs: keep only human text inline. */
function cleanInlineSourceText(text: string): string {
  return text
    .replace(/\[([^\]]*)\]\(\s*https?:\/\/[^\s)]+\s*\)/g, '$1')
    .replace(/<?https?:\/\/[^\s<>]+>?/g, '')
    .replace(/\s*:\s*(?=[.;]|$)/g, '')
    .replace(/\s+([.,;:])/g, '$1')
    .replace(/\s+/g, ' ')
    .trim()
    .replace(/^[—–:;,.\s]+/, '')
    .replace(/[\s;,]+$/, '');
}

/**
 * Parse the bibliographic `## Sources` section into structured cards.
 * Retro-compatible with historical bullet formats (`- **Type** — …`,
 * `- **Type** : …`) and with multi-line items.
 */
function parseSourceItems(block: string, collationFiles: CollationSourceFile[]): { sources: SourceItem[]; sourceUrlCount: number } {
  const rawItems: string[] = [];
  for (const rawLine of block.split(/\r?\n/)) {
    const line = rawLine.trim();
    if (!line) continue;
    const bullet = line.match(/^[-*]\s+(.*)$/);
    if (bullet) {
      rawItems.push(bullet[1].trim());
    } else if (rawItems.length > 0) {
      rawItems[rawItems.length - 1] += ` ${line}`;
    }
  }

  const sources: SourceItem[] = [];
  const urlSet = new Set<string>();

  for (const rawItem of rawItems) {
    if (INTERNAL_SOURCE_LINE.test(rawItem)) continue;

    const refs = extractSourceLinkRefs(rawItem);
    const links = refs.length > 0 ? buildSourceLinks(refs) : [];
    for (const link of links) urlSet.add(link.url);

    const boldPrefix = rawItem.match(/^\*\*([^*]+?)\*\*\s*(?:—|--|:|-)\s*/);
    let body = boldPrefix ? rawItem.slice(boldPrefix[0].length) : rawItem;

    const { citation, note } = splitCitationNote(body);
    const cleanCitation = cleanInlineSourceText(citation);
    const cleanNote = cleanInlineSourceText(note);

    if (!cleanCitation && !cleanNote && links.length === 0) continue;

    const kind = classifySourceKind(boldPrefix ? boldPrefix[1] : '', rawItem, links, collationFiles);
    sources.push({
      kind,
      kindLabel: KIND_LABELS[kind],
      citationHtml: renderInline(cleanCitation || cleanNote),
      noteHtml: cleanNote ? renderInline(cleanNote) : undefined,
      links,
    });
  }

  return { sources, sourceUrlCount: urlSet.size };
}

interface ExtractedSourcesAndFooters {
  body: string;
  sourcesBlock: string | null;
  factCheckNote: string | null;
  draftSourceNote: string | null;
}

/**
 * Extract the bibliographic `## Sources` section and the trailing footer
 * (`*Fact-check …*`, `*Source de première ébauche …*`) out of the prose.
 * Doctrine sections such as `## Sources principales` are left untouched.
 */
function extractSourcesAndFooters(body: string): ExtractedSourcesAndFooters {
  const lines = body.split(/\r?\n/);
  const kept: string[] = [];
  const sourceLines: string[] = [];
  let inSources = false;
  let sourcesFound = false;

  for (const line of lines) {
    const trimmed = line.trim();
    if (inSources) {
      if (/^##\s+/.test(trimmed) || /^---\s*$/.test(trimmed)) {
        inSources = false;
        if (!/^---\s*$/.test(trimmed)) kept.push(line);
        continue;
      }
      sourceLines.push(line);
      continue;
    }
    if (BIBLIOGRAPHIC_SOURCES_HEADING.test(trimmed)) {
      inSources = true;
      sourcesFound = true;
      continue;
    }
    kept.push(line);
  }

  // Trailing footer block: blank lines, the closing `---` and italic metadata lines.
  let footerStart = kept.length;
  let hasFooter = false;
  while (footerStart > 0) {
    const trimmed = kept[footerStart - 1].trim();
    if (trimmed === '' || /^---$/.test(trimmed)) {
      footerStart--;
      continue;
    }
    if (FOOTER_LINE.test(trimmed)) {
      hasFooter = true;
      footerStart--;
      continue;
    }
    break;
  }

  const footerLines = hasFooter ? kept.slice(footerStart) : [];
  const bodyLines = hasFooter ? kept.slice(0, footerStart) : kept;

  let factCheckNote: string | null = null;
  let draftSourceNote: string | null = null;
  for (const line of footerLines) {
    const trimmed = line.trim();
    if (/^\*Fact-check\b/i.test(trimmed)) {
      factCheckNote = trimmed.replace(/^\*/, '').replace(/\*$/, '').replace(/\*/g, '').trim();
    } else if (/^\*Source\s+de\s+première\s+ébau[a-z]+\s*:/i.test(trimmed)) {
      draftSourceNote = trimmed
        .replace(/^\*Source\s+de\s+première\s+ébau[a-z]+\s*:\s*/i, '')
        .replace(/\*\s*$/, '')
        .replace(/\*/g, '')
        .trim();
    }
  }

  return {
    body: bodyLines.join('\n'),
    sourcesBlock: sourcesFound ? sourceLines.join('\n') : null,
    factCheckNote: factCheckNote || null,
    draftSourceNote: draftSourceNote || null,
  };
}

function loadCollationIndex(vaultRoot: string): Map<string, CollationSourceFile[]> {
  const index = new Map<string, CollationSourceFile[]>();
  const sourcesFile = path.join(vaultRoot, '.collation', 'SOURCES.json');
  if (!fs.existsSync(sourcesFile)) return index;
  try {
    const raw = JSON.parse(fs.readFileSync(sourcesFile, 'utf-8')) as {
      fiches?: Record<string, unknown>;
      editions?: Record<string, unknown>;
    };
    const fiches = raw.fiches || {};
    const editions = raw.editions || {};
    for (const [relPath, files] of Object.entries(fiches)) {
      if (!Array.isArray(files)) continue;
      index.set(
        relPath,
        files
          .filter((f): f is string => typeof f === 'string')
          .map((filePath) => ({
            path: filePath,
            edition: typeof editions[filePath] === 'string' ? (editions[filePath] as string) : '',
            githubUrl: `${GITHUB_REPO_URL}/blob/main/${filePath}`,
          }))
      );
    }
  } catch {
    return new Map();
  }
  return index;
}

const GENERIC_NOTE_DESCRIPTIONS = [
  /^synthèse\s+d['’]un\s+texte\s+fondateur\s*:/i,
  /^synthèse\s+top-level\s+pour\s+/i,
  /^contexte\s+historique\s+et\s+point\s+d['’]entrée/i,
  /^synthèse\s+(du\s+mouvement|de\s+l['’]école),?\s+pour\s+lecture/i,
  /^définition\s+rigoureuse,\s+généalogie/i,
];

function cleanHeaderCallout(rawBlockquote: string): { isInternal: boolean; chapeau: string } {
  // Flatten multiline blockquote into lines without leading "> "
  const lines = rawBlockquote
    .split(/\r?\n/)
    .map((l) => l.replace(/^\s*>\s?/, '').trim())
    .filter(Boolean);
  const joined = lines.join(' ');

  const isHeaderMeta =
    /^\*\*(?:Note|Fiche)\s+(?:de\s+|d['’])?(?:concept|œuvre|oeuvre|discipline|période|courant|tradition)\*\*/i.test(
      joined
    ) ||
    /pas\s+de\s+duplication|vivent\s+dans|vit\s+dans|Convention\s+du\s+projet|Convention\s*:\s*tout\s+penseur|Fiche\s+de\s+période\s+parente|hors\s+périmètre\s+de\s+cette\s+note|existent\s+désormais\s+dans\s+`?D_Oeuvres|n['’]ont\s+pas\s+encore\s+de\s+fiche\s+dans/i.test(
      joined
    );

  if (!isHeaderMeta) {
    return { isInternal: false, chapeau: '' };
  }

  // Pure maintainer note with no encyclopedic intro
  if (
    /^\*\*Note\*\*\s*:|hors\s+périmètre|existent\s+désormais\s+dans|Convention\s*:\s*tout\s+penseur/i.test(
      joined
    )
  ) {
    return { isInternal: true, chapeau: '' };
  }

  // Strip the mechanical "**Note de concept** — " prefix
  let text = joined.replace(
    /^\*\*(?:Note|Fiche)\s+(?:de\s+|d['’])?(?:concept|œuvre|oeuvre|discipline|période|courant|tradition)\*\*\s*(?:—|--|:|-)?\s*/i,
    ''
  );

  // Remove internal vault-organization sentences
  text = text
    .replace(/\s*(?:Les\s+fiches|La\s+fiche)[^.!?\n]*?(?:vivent|vit)\s+dans[\s\S]*$/i, '')
    .replace(/\s*Fiche\s+de\s+période\s+parente\s*:[\s\S]*$/i, '')
    .replace(/\s*Chaque\s+sous-période\s+a\s+sa\s+propre\s+fiche[\s\S]*$/i, '')
    .replace(/\s*Convention\s+du\s+projet\s*:[\s\S]*$/i, '')
    .replace(/\s*:?\s*pas\s+de\s+duplication[\s\S]*$/i, '')
    .trim();

  if (!text || text.length < 12) {
    return { isInternal: true, chapeau: '' };
  }
  if (GENERIC_NOTE_DESCRIPTIONS.some((re) => re.test(text))) {
    return { isInternal: true, chapeau: '' };
  }

  return { isInternal: true, chapeau: capitalizeFirst(text) };
}

/**
 * Strip internal Obsidian vault notes, checklists, and housekeeping remarks
 * from the Markdown body before rendering public HTML on philo.page.
 * (Never mutates the source Markdown files or the link graph.)
 */
function sanitizeBodyForWeb(bodyWithoutH1: string): { chapeau: string; body: string } {
  const lines = bodyWithoutH1.split(/\r?\n/);
  const out: string[] = [];
  let chapeau = '';
  let skipSection = false;
  let seenContentHeading = false;

  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    const trimmed = line.trim();

    // Detect H2 sections
    if (/^##\s+/.test(trimmed)) {
      if (/^##\s+À\s+compléter\b/i.test(trimmed)) {
        skipSection = true;
        i++;
        continue;
      }
      skipSection = false;
      seenContentHeading = true;
      // Clean parenthetical vault folder hints inside headings
      const cleanHeading = line.replace(/\s*\(fiches?\s+dans\s+`?C_Philosophes\/?`?[^)]*\)/gi, '');
      out.push(cleanHeading);
      i++;
      continue;
    }

    if (skipSection) {
      i++;
      continue;
    }

    // Group contiguous blockquote lines
    if (trimmed.startsWith('>')) {
      const bqLines: string[] = [];
      while (i < lines.length && lines[i].trim().startsWith('>')) {
        bqLines.push(lines[i]);
        i++;
      }
      const bqRaw = bqLines.join('\n');
      const { isInternal, chapeau: extracted } = cleanHeaderCallout(bqRaw);
      if (isInternal) {
        if (!seenContentHeading && !chapeau && extracted) {
          chapeau = extracted;
        }
        continue;
      }
      out.push(...bqLines);
      continue;
    }

    // Drop standalone repo housekeeping bullets/lines
    if (
      /^\s*[-*]\s+\*\*À\s+relier\b/i.test(line) ||
      /^\s*À\s+relier\s+(?:à|,)/i.test(line) ||
      /^\s*[-*]\s+\*\*À\s+venir\s+en\s+concepts\*\*/i.test(line) ||
      /^\s*[-*]\s+Piste\s+de\s+travail\s*:\s*créer\s+une\s+fiche/i.test(line) ||
      /^\s*\*Mise\s+à\s+jour\s*:.*fiche\s+déplacée\s+depuis/i.test(line)
    ) {
      i++;
      continue;
    }

    // Clean inline parenthetical internal vault hints without removing philosophy content
    const cleanedLine = line
      .replace(/\s*\(cf\.\s*checklist\s+`?(?:0[1-7]_|[A-F]_)[A-Za-z_]+`?[^)]*\)/gi, '')
      .replace(/\s*\(cf\.\s*les\s+fiches\s+de\s+`?C_Philosophes\/?`?\)/gi, '')
      .replace(/\s*;\s*fiche\s+absente\s+du\s+dossier\s+`?C_Philosophes\/?`?/gi, '')
      .replace(/\s*\(Vérifié\s+sur\s+disque\s*:[^)]*\)/gi, '')
      .replace(/\s*—\s*pas\s+encore\s+de\s+fiche(?:s)?\s+dans\s+`?C_Philosophes\/?`?\.?/gi, '.')
      .replace(/\s*:\s*pas\s+encore\s+de\s+fiche(?:s)?\s+dans\s+`?C_Philosophes\/?`?\.?/gi, '.');

    out.push(cleanedLine);
    i++;
  }

  return { chapeau, body: out.join('\n') };
}

function stripMarkdown(md: string): string {
  return md
    .replace(/\[\[([^\]|]+?)(?:\\?\|([^\]]+?))?\]\]/g, (_, target, label) => label || target.split('/').pop() || target)
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/[*_`~]/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

function extractTitle(raw: string, relPath: string): string {
  const match = raw.match(/^#\s+(.+)$/m);
  if (match) {
    return stripMarkdown(match[1]);
  }
  const base = path.basename(relPath, '.md');
  return base.replace(/_/g, ' ');
}

function extractExcerpt(raw: string): string {
  const lines = raw.split(/\r?\n/);
  const paragraphs: string[] = [];
  let buffer: string[] = [];

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) {
      if (buffer.length > 0) {
        paragraphs.push(buffer.join(' '));
        buffer = [];
      }
      continue;
    }
    if (
      trimmed.startsWith('#') ||
      trimmed.startsWith('|') ||
      trimmed.startsWith('---') ||
      trimmed.startsWith('```')
    ) {
      if (buffer.length > 0) {
        paragraphs.push(buffer.join(' '));
        buffer = [];
      }
      continue;
    }
    if (trimmed.startsWith('>')) {
      const cleaned = trimmed.replace(/^>+\s*/, '');
      if (!cleaned.startsWith('**Note') && !cleaned.startsWith('La fiche')) {
        buffer.push(cleaned);
      }
      continue;
    }
    if (trimmed.startsWith('- ') || trimmed.startsWith('* ') || /^\d+\.\s/.test(trimmed)) {
      if (paragraphs.length === 0 && buffer.length === 0) {
        const cleaned = trimmed.replace(/^([-*]|\d+\.)\s+/, '');
        buffer.push(cleaned);
      }
      continue;
    }
    buffer.push(trimmed);
  }
  if (buffer.length > 0) {
    paragraphs.push(buffer.join(' '));
  }

  const best = paragraphs
    .map((p) => stripMarkdown(p))
    .find((p) => p.length > 40);

  if (!best) return '';
  return best.length > 200 ? best.slice(0, 197).replace(/\s+\S*$/, '') + '…' : best;
}

function extractInfobox(raw: string): InfoboxItem[] {
  const items: InfoboxItem[] = [];
  const seen = new Set<string>();
  const lines = raw.split(/\r?\n/).slice(0, 80);
  const allowedLabels = [
    'naissance',
    'décès',
    'mort',
    'époque',
    'période',
    'courant',
    'école',
    'auteur',
    'auteurs',
    'date',
    'publication',
    'édition',
    'langue',
    'tradition',
    'domaine',
    'contexte historique',
    'thèse centrale',
  ];

  for (const line of lines) {
    const m = line.match(/^\s*[-*]\s+\*\*([^:*]+?)\s*:?\*\*\s*:?\s*(.+)$/);
    if (!m) continue;
    const label = m[1].trim();
    const key = label.toLowerCase();
    if (seen.has(key)) continue;
    if (!allowedLabels.some((a) => key.startsWith(a))) continue;
    const value = stripMarkdown(m[2]);
    if (!value) continue;
    seen.add(key);
    items.push({
      label,
      value: value.length > 140 ? value.slice(0, 137).replace(/\s+\S*$/, '') + '…' : value,
    });
    if (items.length >= 6) break;
  }
  return items;
}

function detectVerification(input: {
  collationFiles: CollationSourceFile[];
  sources: SourceItem[];
  sourceUrlCount: number;
  factCheckNote: string | null;
}): { status: 'collated' | 'verified' | 'standard'; label: string } {
  const { collationFiles, sources, sourceUrlCount, factCheckNote } = input;

  if (collationFiles.length > 0) {
    const count = collationFiles.length;
    return {
      status: 'collated',
      label: `Citations collationnées (${count} texte${count > 1 ? 's' : ''})`,
    };
  }
  const hasAuthoritative = sources.some((source) => source.links.some((link) => link.isAuthoritative));
  if (sourceUrlCount >= 1 && hasAuthoritative) {
    return {
      status: 'verified',
      label: `${sourceUrlCount} source${sourceUrlCount > 1 ? 's' : ''} vérifiée${sourceUrlCount > 1 ? 's' : ''}`,
    };
  }
  if (factCheckNote && sources.length > 0) {
    return { status: 'verified', label: 'Références vérifiées' };
  }
  return { status: 'standard', label: 'Fiche encyclopédique' };
}

function walkMarkdownFiles(vaultRoot: string): string[] {
  const results: string[] = [];
  const roots = Object.keys(ROOT_TO_CATEGORY);

  function walk(dir: string) {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    for (const entry of entries) {
      if (entry.name.startsWith('.')) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else if (entry.isFile() && entry.name.endsWith('.md') && entry.name !== '_TEMPLATE.md') {
        results.push(full);
      }
    }
  }

  for (const r of roots) {
    const abs = path.join(vaultRoot, r);
    if (fs.existsSync(abs) && fs.statSync(abs).isDirectory()) {
      walk(abs);
    }
  }

  return results.sort();
}

let cachedVault: VaultData | null = null;

export function getVault(): VaultData {
  if (cachedVault) return cachedVault;

  const vaultRoot = resolveVaultRoot();
  const absFiles = walkMarkdownFiles(vaultRoot);
  const collationByRelPath = loadCollationIndex(vaultRoot);
  const gitModifiedByRelPath = loadGitLastModifiedDates(vaultRoot);

  // Pass 1: register all slugs, public URLs, titles & case-insensitive lookup
  const slugSet = new Set<string>();
  const lowerToSlug = new Map<string, string>();
  const slugToPublicUrl = new Map<string, string>();
  const slugToTitle = new Map<string, string>();
  const rawRecords: Array<{
    absPath: string;
    relPath: string;
    slug: string;
    publicSlug: string;
    rootFolder: string;
    category: CategoryKey;
    title: string;
    rawMarkdown: string;
  }> = [];

  for (const absPath of absFiles) {
    const relPath = path.relative(vaultRoot, absPath).split(path.sep).join('/');
    const slug = relPath.replace(/\.md$/, '');
    const publicSlug = computePublicSlug(relPath);
    const rootFolder = relPath.split('/')[0];
    const category = ROOT_TO_CATEGORY[rootFolder];
    if (!category) continue;

    const rawMarkdown = fs.readFileSync(absPath, 'utf-8');
    const title = extractTitle(rawMarkdown, relPath);

    slugSet.add(slug);
    lowerToSlug.set(slug.toLowerCase(), slug);
    slugToPublicUrl.set(slug, `/${publicSlug}/`);
    slugToTitle.set(slug, title);

    rawRecords.push({
      absPath,
      relPath,
      slug,
      publicSlug,
      rootFolder,
      category,
      title,
      rawMarkdown,
    });
  }

  function resolveTargetSlug(rawTarget: string, fromRelPath: string): { slug?: string; externalUrl?: string; categoryKey?: CategoryKey } {
    const cleaned = rawTarget.trim().replace(/\\$/, '').trim();
    if (!cleaned) return {};
    if (/^https?:\/\//i.test(cleaned)) {
      return { externalUrl: cleaned };
    }

    const [pathPart] = cleaned.split('#');
    const withoutMd = pathPart.replace(/\.md$/i, '').replace(/\/+$/, '');
    if (!withoutMd) return {};

    // Direct root category folder link (e.g., E_Concepts or ../../E_Concepts/)
    const fromDir = path.dirname(fromRelPath);
    const candidates: string[] = [];

    if (!withoutMd.startsWith('.')) {
      candidates.push(withoutMd.replace(/^\/+/, ''));
    }
    const relResolved = path.posix.normalize(path.posix.join(fromDir, withoutMd)).replace(/^\/+/, '');
    candidates.push(relResolved);

    for (const cand of candidates) {
      if (slugSet.has(cand)) return { slug: cand };
      const ci = lowerToSlug.get(cand.toLowerCase());
      if (ci) return { slug: ci };
      const nested = `${cand}/${path.posix.basename(cand)}`;
      if (slugSet.has(nested)) return { slug: nested };
      const nestedCi = lowerToSlug.get(nested.toLowerCase());
      if (nestedCi) return { slug: nestedCi };
      const periodIndex = `${cand}/periode`;
      if (slugSet.has(periodIndex)) return { slug: periodIndex };
      const periodIndexCi = lowerToSlug.get(periodIndex.toLowerCase());
      if (periodIndexCi) return { slug: periodIndexCi };
      if (ROOT_TO_CATEGORY[cand]) return { categoryKey: ROOT_TO_CATEGORY[cand] };
    }

    // Fallback: GitHub file link if it exists in repo root (e.g., VERIFICATION.md, INDEX.md)
    const fallbackPath = relResolved.endsWith('.md') ? relResolved : `${relResolved}.md`;
    if (fs.existsSync(path.join(vaultRoot, fallbackPath))) {
      return { externalUrl: `${GITHUB_REPO_URL}/blob/main/${fallbackPath}` };
    }

    return {};
  }

  // Pass 2: render Markdown, resolve links, record graph edges
  const entries: VaultEntry[] = [];
  const bySlug = new Map<string, VaultEntry>();
  const backlinksMap = new Map<string, Set<string>>();
  let totalLinks = 0;

  for (const rec of rawRecords) {
    const outgoingSet = new Set<string>();
    const toc: TocItem[] = [];
    const seenHeadingIds = new Map<string, number>();

    // Strip the first H1 from body since the page layout renders the title prominently
    const bodyWithoutH1 = rec.rawMarkdown.replace(/^#\s+.+\r?\n?/, '');

    // Preserve all graph edges from the raw Markdown (including any links in stripped sections)
    for (const m of bodyWithoutH1.matchAll(/\[\[([^\]]+)\]\]/g)) {
      const inner = m[1];
      const pipeIdx = inner.search(/\\?\|/);
      const targetRaw = (pipeIdx !== -1 ? inner.slice(0, pipeIdx).replace(/\\$/, '') : inner).trim();
      const resolved = resolveTargetSlug(targetRaw, rec.relPath);
      if (resolved.slug) outgoingSet.add(resolved.slug);
    }
    for (const m of bodyWithoutH1.matchAll(/(?<!\[)\[[^\]]+\]\(([^)]+)\)/g)) {
      const href = m[1].trim();
      if (href && !/^(?:https?:|mailto:|#|\/)/i.test(href)) {
        const resolved = resolveTargetSlug(href, rec.relPath);
        if (resolved.slug) outgoingSet.add(resolved.slug);
      }
    }

    // Extract the bibliographic sources and trailing footers before sanitizing the prose
    const extracted = extractSourcesAndFooters(bodyWithoutH1);
    const collationFiles = collationByRelPath.get(rec.relPath) || [];
    const { sources, sourceUrlCount } = extracted.sourcesBlock
      ? parseSourceItems(extracted.sourcesBlock, collationFiles)
      : { sources: [], sourceUrlCount: 0 };

    // Sanitize internal Obsidian notes, checklists & raw vault hints for public web rendering
    const { chapeau: rawChapeau, body: webBody } = sanitizeBodyForWeb(extracted.body);

    function rewriteWikilinks(text: string): string {
      return text.replace(/\[\[([^\]]+)\]\]/g, (_full, inner: string) => {
        // Split on unescaped or escaped pipe
        const pipeIdx = inner.search(/\\?\|/);
        let targetRaw = inner;
        let label = '';
        if (pipeIdx !== -1) {
          targetRaw = inner.slice(0, pipeIdx).replace(/\\$/, '').trim();
          label = inner.slice(pipeIdx).replace(/^\\?\|/, '').trim();
        } else {
          targetRaw = inner.trim();
        }

        const anchorMatch = targetRaw.match(/#(.+)$/);
        const anchor = anchorMatch ? `#${slugifyHeading(anchorMatch[1])}` : '';
        const resolved = resolveTargetSlug(targetRaw, rec.relPath);

        const fallbackLabel =
          (resolved.slug ? slugToTitle.get(resolved.slug) : undefined) ||
          (resolved.categoryKey ? CATEGORY_BY_KEY[resolved.categoryKey].shortLabel : undefined) ||
          targetRaw
            .split('#')[0]
            .split('/')
            .pop()
            ?.replace(/\.md$/i, '')
            .replace(/_/g, ' ') ||
          targetRaw;

        const displayLabel = label && !isRawVaultPathLabel(label) ? label : fallbackLabel;

        if (resolved.slug) {
          outgoingSet.add(resolved.slug);
          const cleanUrl = slugToPublicUrl.get(resolved.slug) || `/${resolved.slug}/`;
          return `[${displayLabel}](${cleanUrl}${anchor})`;
        }
        if (resolved.categoryKey) {
          return `[${displayLabel}](/categorie/${resolved.categoryKey}/)`;
        }
        if (resolved.externalUrl) {
          return `[${displayLabel}](${resolved.externalUrl})`;
        }
        return displayLabel;
      });
    }

    // Rewrite [[wikilinks]] to standard Markdown links before passing to marked
    const preprocessed = rewriteWikilinks(webBody);
    const chapeauHtml = rawChapeau
      ? (marked.parseInline(rewriteWikilinks(rawChapeau), { gfm: true }) as string)
      : '';

    const renderer = new Renderer();
    const defaultLink = renderer.link.bind(renderer);

    renderer.heading = function ({ tokens, depth }) {
      const htmlText = this.parser.parseInline(tokens);
      const plainText = decodeHtmlEntities(htmlText.replace(/<[^>]+>/g, '')).trim();
      let baseId = slugifyHeading(plainText) || `section-${toc.length + 1}`;
      const count = seenHeadingIds.get(baseId) || 0;
      seenHeadingIds.set(baseId, count + 1);
      const id = count > 0 ? `${baseId}-${count + 1}` : baseId;

      if (depth === 2 || depth === 3) {
        toc.push({ depth, text: plainText, id });
      }
      return `<h${depth} id="${id}"><a class="heading-anchor" href="#${id}" aria-hidden="true">#</a>${htmlText}</h${depth}>\n`;
    };

    renderer.link = function (token) {
      let href = token.href || '';
      let overrideLabel: string | null = null;
      if (href && !href.startsWith('http://') && !href.startsWith('https://') && !href.startsWith('mailto:') && !href.startsWith('#') && !href.startsWith('/')) {
        const anchorMatch = href.match(/#(.+)$/);
        const anchor = anchorMatch ? `#${slugifyHeading(anchorMatch[1])}` : '';
        const resolved = resolveTargetSlug(href, rec.relPath);
        if (resolved.slug) {
          outgoingSet.add(resolved.slug);
          href = `${slugToPublicUrl.get(resolved.slug) || `/${resolved.slug}/`}${anchor}`;
          if (isRawVaultPathLabel(token.text || '')) {
            overrideLabel = slugToTitle.get(resolved.slug) || null;
          }
        } else if (resolved.categoryKey) {
          href = `/categorie/${resolved.categoryKey}/`;
          if (isRawVaultPathLabel(token.text || '')) {
            overrideLabel = CATEGORY_BY_KEY[resolved.categoryKey].shortLabel;
          }
        } else if (resolved.externalUrl) {
          href = resolved.externalUrl;
        }
      }
      const isExternal = /^https?:\/\//i.test(href);
      let rendered: string;
      if (overrideLabel) {
        const safeHref = href.replace(/"/g, '&quot;');
        const safeLabel = overrideLabel.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        rendered = `<a href="${safeHref}">${safeLabel}</a>`;
      } else {
        rendered = defaultLink({ ...token, href });
      }
      if (isExternal) {
        return rendered.replace('<a ', '<a class="external-link" target="_blank" rel="noopener noreferrer" ');
      }
      return rendered;
    };

    const html = marked.parse(preprocessed, {
      gfm: true,
      breaks: false,
      renderer,
    }) as string;

    // The dedicated `#sources` section is rendered after the prose; expose it in the TOC.
    toc.push({ depth: 2, text: 'Sources & références', id: 'sources' });

    const title = rec.title;
    const chapeauPlain = rawChapeau ? stripMarkdown(rawChapeau) : '';
    const excerpt =
      chapeauPlain.length > 30
        ? chapeauPlain.length > 200
          ? chapeauPlain.slice(0, 197).replace(/\s+\S*$/, '') + '…'
          : chapeauPlain
        : extractExcerpt(webBody);
    const infobox = extractInfobox(rec.rawMarkdown);
    const verification = detectVerification({
      collationFiles,
      sources,
      sourceUrlCount,
      factCheckNote: extracted.factCheckNote,
    });
    const lineCount = rec.rawMarkdown.split(/\r?\n/).length;
    const wordCount = stripMarkdown(rec.rawMarkdown).split(/\s+/).filter(Boolean).length;
    totalLinks += outgoingSet.size;
    const modifiedDate =
      gitModifiedByRelPath.get(rec.relPath) ?? extractLatestFooterDate(rec.rawMarkdown);
    const isPeriodHub = path.posix.basename(rec.relPath).toLowerCase() === 'periode.md';

    const entry: VaultEntry = {
      slug: rec.slug,
      publicSlug: rec.publicSlug,
      url: `/${rec.publicSlug}/`,
      relPath: rec.relPath,
      rootFolder: rec.rootFolder,
      category: rec.category,
      title,
      chapeau: chapeauHtml,
      excerpt,
      rawMarkdown: rec.rawMarkdown,
      html,
      toc,
      infobox,
      lineCount,
      wordCount,
      outgoingSlugs: Array.from(outgoingSet),
      backlinkSlugs: [],
      verificationStatus: verification.status,
      verificationLabel: verification.label,
      githubUrl: `${GITHUB_REPO_URL}/blob/main/${rec.relPath}`,
      sources,
      sourceUrlCount,
      collationFiles,
      factCheckNote: extracted.factCheckNote,
      draftSourceNote: extracted.draftSourceNote,
      modifiedDate,
      isPeriodHub,
    };

    entries.push(entry);
    bySlug.set(entry.slug, entry);

    for (const targetSlug of outgoingSet) {
      if (targetSlug === entry.slug) continue;
      if (!backlinksMap.has(targetSlug)) {
        backlinksMap.set(targetSlug, new Set());
      }
      backlinksMap.get(targetSlug)!.add(entry.slug);
    }
  }

  // Pass 3: attach backlinks and group by category
  const byCategory: Record<CategoryKey, VaultEntry[]> = {
    philosophes: [],
    oeuvres: [],
    concepts: [],
    periodes: [],
    disciplines: [],
    traditions: [],
    contemporains: [],
  };

  let collatedCount = 0;
  for (const entry of entries) {
    entry.backlinkSlugs = Array.from(backlinksMap.get(entry.slug) || []).sort((a, b) => {
      const ea = bySlug.get(a)?.title || a;
      const eb = bySlug.get(b)?.title || b;
      return ea.localeCompare(eb, 'fr');
    });
    byCategory[entry.category].push(entry);
    if (entry.verificationStatus === 'collated') collatedCount++;
  }

  for (const key of Object.keys(byCategory) as CategoryKey[]) {
    byCategory[key].sort((a, b) => a.title.localeCompare(b.title, 'fr'));
  }

  cachedVault = {
    entries,
    bySlug,
    byCategory,
    stats: {
      totalEntries: entries.length,
      totalLinks,
      philosophersCount: byCategory.philosophes.length + byCategory.contemporains.length,
      worksCount: byCategory.oeuvres.length,
      conceptsCount: byCategory.concepts.length,
      collatedCount,
    },
  };

  return cachedVault;
}
