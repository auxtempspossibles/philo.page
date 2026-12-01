import type { APIRoute } from 'astro';
import { CATEGORY_BY_KEY, getVault, type VaultEntry } from '../../lib/vault';

const PERIOD_PREFIXES = [
  '01_Antiquite/',
  '02_Moyen_Age/',
  '03_Renaissance/',
  '04_Modernite/',
  '05_XIXe_Siecle/',
  '06_Xxe_Siecle/',
  '07_Contemporain/',
];

function inferPeriodIdx(entry: VaultEntry): number {
  for (let i = 0; i < PERIOD_PREFIXES.length; i++) {
    if (entry.relPath.startsWith(PERIOD_PREFIXES[i])) return i;
  }
  if (entry.category === 'contemporains') return 6;

  // Infer from linked period hubs (outgoing or backlinks)
  const counts = new Array(7).fill(0);
  const allLinks = [...entry.outgoingSlugs, ...entry.backlinkSlugs];
  for (const slug of allLinks) {
    for (let i = 0; i < PERIOD_PREFIXES.length; i++) {
      if (slug.startsWith(PERIOD_PREFIXES[i])) {
        counts[i]++;
      }
    }
  }
  let bestIdx = -1;
  let bestCount = 0;
  for (let i = 0; i < counts.length; i++) {
    if (counts[i] > bestCount) {
      bestCount = counts[i];
      bestIdx = i;
    }
  }
  return bestIdx;
}

export const GET: APIRoute = () => {
  const vault = getVault();

  const nodes = vault.entries.map((e) => {
    const cat = CATEGORY_BY_KEY[e.category];
    const uniqueNeighbors = new Set([...e.outgoingSlugs, ...e.backlinkSlugs]);
    uniqueNeighbors.delete(e.slug);
    return {
      id: e.slug,
      title: e.title,
      url: e.url,
      category: e.category,
      categoryLabel: cat.shortLabel,
      color: cat.accent,
      excerpt: e.excerpt,
      degree: uniqueNeighbors.size,
      outgoingCount: e.outgoingSlugs.length,
      backlinkCount: e.backlinkSlugs.length,
      periodIdx: inferPeriodIdx(e),
      verificationStatus: e.verificationStatus,
    };
  });

  const edgeSeen = new Set<string>();
  const links: Array<{ source: string; target: string }> = [];

  for (const e of vault.entries) {
    for (const target of e.outgoingSlugs) {
      if (target === e.slug || !vault.bySlug.has(target)) continue;
      const key = e.slug < target ? `${e.slug}::${target}` : `${target}::${e.slug}`;
      if (edgeSeen.has(key)) continue;
      edgeSeen.add(key);
      links.push({ source: e.slug, target });
    }
  }

  return new Response(
    JSON.stringify({
      periods: [
        'Antiquité',
        'Moyen Âge',
        'Renaissance',
        'Modernité',
        'XIXᵉ siècle',
        'XXᵉ siècle',
        'Contemporain',
      ],
      nodes,
      links,
    }),
    {
      headers: { 'Content-Type': 'application/json; charset=utf-8' },
    }
  );
};
