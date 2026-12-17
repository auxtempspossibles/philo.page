import {
  GITHUB_REPO_URL,
  type CategoryMeta,
  type VaultData,
  type VaultEntry,
} from './vault';

export const SITE_URL = 'https://philo.page';
export const SITE_NAME = 'philo.page';
export const DEFAULT_OG_IMAGE = `${SITE_URL}/og-image.png`;
export const DEFAULT_DESCRIPTION =
  'Encyclopédie philosophique ouverte, sourcée et reliée — penseurs, œuvres collationnées, concepts, périodes et traditions du monde.';

export interface BreadcrumbItem {
  name: string;
  url: string;
}

/**
 * Extrait une date ISO (AAAA-MM-JJ) depuis la note de fact-check d'une fiche.
 */
export function extractFactCheckDate(factCheckNote: string | null): string | undefined {
  if (!factCheckNote) return undefined;
  const match = factCheckNote.match(/\b(20\d{2}-\d{2}-\d{2})\b/);
  if (!match) return undefined;
  const iso = match[1];
  const [year, month, day] = iso.split('-').map(Number);
  if (month < 1 || month > 12 || day < 1 || day > 31) return undefined;
  const parsed = new Date(`${iso}T00:00:00Z`);
  if (
    Number.isNaN(parsed.getTime()) ||
    parsed.getUTCFullYear() !== year ||
    parsed.getUTCMonth() + 1 !== month ||
    parsed.getUTCDate() !== day
  ) {
    return undefined;
  }
  return iso;
}

/**
 * Date de dernière modification retenue pour une fiche, au format ISO (AAAA-MM-JJ) :
 * dernier commit git du Markdown (calculé dans `vault.ts`), avec repli sur le pied de fiche.
 * Même source pour l'affichage, `article:modified_time`, JSON-LD `dateModified` et le sitemap.
 */
export function getEntryModifiedDate(
  entry: Pick<VaultEntry, 'modifiedDate' | 'factCheckNote'>
): string | undefined {
  return entry.modifiedDate ?? extractFactCheckDate(entry.factCheckNote);
}

const FRENCH_MONTHS = [
  'janvier',
  'février',
  'mars',
  'avril',
  'mai',
  'juin',
  'juillet',
  'août',
  'septembre',
  'octobre',
  'novembre',
  'décembre',
];

/**
 * Formate une date ISO (AAAA-MM-JJ) en date française longue (« 17 décembre 2026 »).
 */
export function formatFrenchLongDate(iso: string | null | undefined): string | undefined {
  if (!iso) return undefined;
  const match = iso.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!match) return undefined;
  const year = Number(match[1]);
  const month = Number(match[2]);
  const day = Number(match[3]);
  if (month < 1 || month > 12 || day < 1 || day > 31) return undefined;
  const parsed = new Date(Date.UTC(year, month - 1, day));
  if (
    parsed.getUTCFullYear() !== year ||
    parsed.getUTCMonth() !== month - 1 ||
    parsed.getUTCDate() !== day
  ) {
    return undefined;
  }
  return `${day === 1 ? '1er' : day} ${FRENCH_MONTHS[month - 1]} ${year}`;
}

/**
 * Raccourcit proprement une meta description autour de 160 caractères sans couper un mot.
 */
export function formatMetaDescription(text: string, maxLength = 160): string {
  const clean = text.replace(/\s+/g, ' ').trim();
  if (clean.length <= maxLength) return clean;
  const clipped = clean.slice(0, maxLength - 1).replace(/\s+\S*$/, '').replace(/[,;:\-–—]+$/, '');
  return `${clipped}…`;
}

export function absoluteUrl(pathname: string): string {
  if (/^https?:\/\//i.test(pathname)) return pathname;
  return new URL(pathname, SITE_URL).toString();
}

export function buildBreadcrumbJsonLd(items: BreadcrumbItem[]): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, idx) => ({
      '@type': 'ListItem',
      position: idx + 1,
      name: item.name,
      item: absoluteUrl(item.url),
    })),
  };
}

export function buildWebsiteJsonLd(description = DEFAULT_DESCRIPTION): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'Organization',
        '@id': `${SITE_URL}/#organization`,
        name: SITE_NAME,
        url: `${SITE_URL}/`,
        logo: {
          '@type': 'ImageObject',
          url: DEFAULT_OG_IMAGE,
        },
        sameAs: [GITHUB_REPO_URL],
      },
      {
        '@type': 'WebSite',
        '@id': `${SITE_URL}/#website`,
        url: `${SITE_URL}/`,
        name: SITE_NAME,
        description,
        inLanguage: 'fr',
        publisher: {
          '@id': `${SITE_URL}/#organization`,
        },
      },
    ],
  };
}

export function buildCollectionPageJsonLd(
  catMeta: CategoryMeta,
  entries: VaultEntry[]
): Record<string, unknown> {
  const pageUrl = absoluteUrl(`/categorie/${catMeta.key}/`);
  return {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'CollectionPage',
        '@id': `${pageUrl}#webpage`,
        url: pageUrl,
        name: catMeta.label,
        description: catMeta.description,
        inLanguage: 'fr',
        isPartOf: {
          '@type': 'WebSite',
          '@id': `${SITE_URL}/#website`,
          name: SITE_NAME,
          url: `${SITE_URL}/`,
        },
        numberOfItems: entries.length,
      },
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          {
            '@type': 'ListItem',
            position: 1,
            name: 'Accueil',
            item: `${SITE_URL}/`,
          },
          {
            '@type': 'ListItem',
            position: 2,
            name: catMeta.label,
            item: pageUrl,
          },
        ],
      },
    ],
  };
}

function collectSourceUrls(entry: VaultEntry): string[] {
  const urls: string[] = [];
  const seen = new Set<string>();
  for (const source of entry.sources) {
    for (const link of source.links) {
      if (!link.url || seen.has(link.url)) continue;
      seen.add(link.url);
      urls.push(link.url);
    }
  }
  return urls;
}

function collectIdentitySameAs(sourceUrls: string[]): string[] {
  const identityHosts = [
    'wikidata.org',
    'wikipedia.org',
    'plato.stanford.edu',
    'iep.utm.edu',
    'britannica.com',
    'data.bnf.fr',
  ];
  return sourceUrls
    .filter((url) => {
      try {
        const host = new URL(url).hostname.replace(/^www\./, '').toLowerCase();
        return identityHosts.some((h) => host === h || host.endsWith(`.${h}`));
      } catch {
        return false;
      }
    })
    .slice(0, 6);
}

function findWorkAuthor(entry: VaultEntry, vault: VaultData): VaultEntry | undefined {
  if (entry.category !== 'oeuvres') return undefined;
  const authorLineMatch = entry.rawMarkdown.match(/^\s*Auteur\s*:\s*(.+)$/im);
  if (authorLineMatch) {
    const linkMatch = authorLineMatch[1].match(/\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]+)?\]\]/);
    if (linkMatch) {
      const target = linkMatch[1].trim().replace(/\.md$/i, '');
      const direct = vault.bySlug.get(target);
      if (direct) return direct;
    }
  }
  for (const slug of entry.outgoingSlugs) {
    const target = vault.bySlug.get(slug);
    if (target && (target.category === 'philosophes' || target.category === 'contemporains')) {
      return target;
    }
  }
  return undefined;
}

export function buildEntryJsonLd(
  entry: VaultEntry,
  catMeta: CategoryMeta,
  vault: VaultData
): Record<string, unknown> {
  const pageUrl = absoluteUrl(entry.url);
  const categoryUrl = absoluteUrl(`/categorie/${catMeta.key}/`);
  const description = formatMetaDescription(
    entry.excerpt || `${entry.title} — ${catMeta.label} sur ${SITE_NAME}`
  );
  const modifiedDate = getEntryModifiedDate(entry);
  const sourceUrls = collectSourceUrls(entry);

  let aboutEntity: Record<string, unknown>;
  if (entry.category === 'philosophes' || entry.category === 'contemporains') {
    const sameAs = collectIdentitySameAs(sourceUrls);
    aboutEntity = {
      '@type': 'Person',
      name: entry.title,
      description,
      url: pageUrl,
      ...(sameAs.length > 0 ? { sameAs } : {}),
    };
  } else if (entry.category === 'oeuvres') {
    const authorEntry = findWorkAuthor(entry, vault);
    aboutEntity = {
      '@type': 'Book',
      name: entry.title,
      description,
      url: pageUrl,
      ...(authorEntry
        ? {
            author: {
              '@type': 'Person',
              name: authorEntry.title,
              url: absoluteUrl(authorEntry.url),
            },
          }
        : {}),
    };
  } else {
    aboutEntity = {
      '@type': 'DefinedTerm',
      name: entry.title,
      description,
      url: pageUrl,
      inDefinedTermSet: {
        '@type': 'DefinedTermSet',
        name: `${catMeta.label} — ${SITE_NAME}`,
        url: categoryUrl,
      },
    };
  }

  const articleNode: Record<string, unknown> = {
    '@type': 'Article',
    '@id': `${pageUrl}#article`,
    headline: entry.title,
    name: entry.title,
    description,
    url: pageUrl,
    mainEntityOfPage: {
      '@type': 'WebPage',
      '@id': pageUrl,
    },
    inLanguage: 'fr',
    articleSection: catMeta.label,
    wordCount: entry.wordCount,
    image: DEFAULT_OG_IMAGE,
    about: aboutEntity,
    isPartOf: {
      '@type': 'WebSite',
      '@id': `${SITE_URL}/#website`,
      name: SITE_NAME,
      url: `${SITE_URL}/`,
    },
    publisher: {
      '@type': 'Organization',
      '@id': `${SITE_URL}/#organization`,
      name: SITE_NAME,
      url: `${SITE_URL}/`,
      logo: {
        '@type': 'ImageObject',
        url: DEFAULT_OG_IMAGE,
      },
    },
    ...(modifiedDate ? { dateModified: modifiedDate } : {}),
    ...(sourceUrls.length > 0 ? { citation: sourceUrls.slice(0, 12) } : {}),
  };

  const breadcrumbNode = {
    '@type': 'BreadcrumbList',
    itemListElement: [
      {
        '@type': 'ListItem',
        position: 1,
        name: 'Accueil',
        item: `${SITE_URL}/`,
      },
      {
        '@type': 'ListItem',
        position: 2,
        name: catMeta.label,
        item: categoryUrl,
      },
      {
        '@type': 'ListItem',
        position: 3,
        name: entry.title,
        item: pageUrl,
      },
    ],
  };

  return {
    '@context': 'https://schema.org',
    '@graph': [articleNode, breadcrumbNode],
  };
}
