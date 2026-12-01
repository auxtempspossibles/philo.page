import fs from 'node:fs';
import path from 'node:path';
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

export const GITHUB_REPO_URL = 'https://github.com/soloofboom/Philo';

export interface TocItem {
  depth: number;
  text: string;
  id: string;
}

export interface InfoboxItem {
  label: string;
  value: string;
}

export interface VaultEntry {
  slug: string;
  url: string;
  relPath: string;
  rootFolder: string;
  category: CategoryKey;
  title: string;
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

function detectVerification(raw: string): { status: 'collated' | 'verified' | 'standard'; label: string } {
  if (/collationn[ée]e?s?\s+sur\s+l['’]imprim[ée]|collationn[ée]e?s?\s*\(/i.test(raw)) {
    return { status: 'collated', label: 'Citations collationnées sur imprimé' };
  }
  if (/Fact-check|Stephanus|Bekker|Gallica|Internet Archive|Wikisource/i.test(raw)) {
    return { status: 'verified', label: 'Références primaires sourcées' };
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

  // Pass 1: register all slugs & case-insensitive lookup
  const slugSet = new Set<string>();
  const lowerToSlug = new Map<string, string>();
  const rawRecords: Array<{
    absPath: string;
    relPath: string;
    slug: string;
    rootFolder: string;
    category: CategoryKey;
    rawMarkdown: string;
  }> = [];

  for (const absPath of absFiles) {
    const relPath = path.relative(vaultRoot, absPath).split(path.sep).join('/');
    const slug = relPath.replace(/\.md$/, '');
    const rootFolder = relPath.split('/')[0];
    const category = ROOT_TO_CATEGORY[rootFolder];
    if (!category) continue;

    slugSet.add(slug);
    lowerToSlug.set(slug.toLowerCase(), slug);

    const rawMarkdown = fs.readFileSync(absPath, 'utf-8');
    rawRecords.push({
      absPath,
      relPath,
      slug,
      rootFolder,
      category,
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

    // Rewrite [[wikilinks]] to standard Markdown links before passing to marked
    const preprocessed = bodyWithoutH1.replace(
      /\[\[([^\]]+)\]\]/g,
      (_full, inner: string) => {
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
        const displayLabel =
          label ||
          targetRaw
            .split('#')[0]
            .split('/')
            .pop()
            ?.replace(/\.md$/i, '')
            .replace(/_/g, ' ') ||
          targetRaw;

        const resolved = resolveTargetSlug(targetRaw, rec.relPath);
        if (resolved.slug) {
          outgoingSet.add(resolved.slug);
          totalLinks++;
          return `[${displayLabel}](/${resolved.slug}/${anchor})`;
        }
        if (resolved.categoryKey) {
          return `[${displayLabel}](/categorie/${resolved.categoryKey}/)`;
        }
        if (resolved.externalUrl) {
          return `[${displayLabel}](${resolved.externalUrl})`;
        }
        return displayLabel;
      }
    );

    const renderer = new Renderer();
    const defaultLink = renderer.link.bind(renderer);

    renderer.heading = function ({ tokens, depth }) {
      const htmlText = this.parser.parseInline(tokens);
      const plainText = htmlText.replace(/<[^>]+>/g, '').trim();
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
      if (href && !href.startsWith('http://') && !href.startsWith('https://') && !href.startsWith('mailto:') && !href.startsWith('#') && !href.startsWith('/')) {
        const anchorMatch = href.match(/#(.+)$/);
        const anchor = anchorMatch ? `#${slugifyHeading(anchorMatch[1])}` : '';
        const resolved = resolveTargetSlug(href, rec.relPath);
        if (resolved.slug) {
          outgoingSet.add(resolved.slug);
          totalLinks++;
          href = `/${resolved.slug}/${anchor}`;
        } else if (resolved.categoryKey) {
          href = `/categorie/${resolved.categoryKey}/`;
        } else if (resolved.externalUrl) {
          href = resolved.externalUrl;
        }
      }
      const isExternal = /^https?:\/\//i.test(href);
      const rendered = defaultLink({ ...token, href });
      if (isExternal) {
        return rendered.replace('<a ', '<a target="_blank" rel="noopener noreferrer" ');
      }
      return rendered;
    };

    const html = marked.parse(preprocessed, {
      gfm: true,
      breaks: false,
      renderer,
    }) as string;

    const title = extractTitle(rec.rawMarkdown, rec.relPath);
    const excerpt = extractExcerpt(rec.rawMarkdown);
    const infobox = extractInfobox(rec.rawMarkdown);
    const verification = detectVerification(rec.rawMarkdown);
    const lineCount = rec.rawMarkdown.split(/\r?\n/).length;
    const wordCount = stripMarkdown(rec.rawMarkdown).split(/\s+/).filter(Boolean).length;

    const entry: VaultEntry = {
      slug: rec.slug,
      url: `/${rec.slug}/`,
      relPath: rec.relPath,
      rootFolder: rec.rootFolder,
      category: rec.category,
      title,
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
