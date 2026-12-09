import type { APIRoute } from 'astro';
import { CATEGORIES, getVault } from '../lib/vault';
import { SITE_URL, extractFactCheckDate } from '../lib/seo';

interface SitemapEntry {
  loc: string;
  lastmod?: string;
  priority: string;
  changefreq?: 'daily' | 'weekly' | 'monthly';
}

function escapeXml(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

export const GET: APIRoute = () => {
  const vault = getVault();
  const urls: SitemapEntry[] = [];

  // Accueil
  urls.push({
    loc: `${SITE_URL}/`,
    priority: '1.0',
    changefreq: 'weekly',
  });

  // Pages de catégories
  for (const cat of CATEGORIES) {
    urls.push({
      loc: `${SITE_URL}/categorie/${cat.key}/`,
      priority: '0.8',
      changefreq: 'weekly',
    });
  }

  // Pages éditoriales et outils
  const staticPages: Array<{ path: string; priority: string; changefreq: 'weekly' | 'monthly' }> = [
    { path: '/graphe/', priority: '0.7', changefreq: 'weekly' },
    { path: '/empreinte/', priority: '0.7', changefreq: 'weekly' },
    { path: '/documentation/', priority: '0.6', changefreq: 'monthly' },
    { path: '/documentation/signes/', priority: '0.5', changefreq: 'monthly' },
    { path: '/documentation/fiches/', priority: '0.5', changefreq: 'monthly' },
    { path: '/documentation/outils/', priority: '0.5', changefreq: 'monthly' },
    { path: '/contribuer/', priority: '0.6', changefreq: 'monthly' },
  ];

  for (const page of staticPages) {
    urls.push({
      loc: `${SITE_URL}${page.path}`,
      priority: page.priority,
      changefreq: page.changefreq,
    });
  }

  // Toutes les fiches canoniques (sans les anciennes URLs de redirection)
  const sortedEntries = vault.entries
    .slice()
    .sort((a, b) => a.url.localeCompare(b.url, 'en'));

  for (const entry of sortedEntries) {
    const lastmod = extractFactCheckDate(entry.factCheckNote);
    const priority =
      entry.verificationStatus === 'collated'
        ? '0.9'
        : entry.category === 'philosophes' || entry.category === 'oeuvres' || entry.category === 'concepts'
        ? '0.8'
        : '0.7';

    urls.push({
      loc: `${SITE_URL}${entry.url}`,
      lastmod,
      priority,
      changefreq: 'monthly',
    });
  }

  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls.map((item) => {
      const lines = [`  <url>`, `    <loc>${escapeXml(item.loc)}</loc>`];
      if (item.lastmod) {
        lines.push(`    <lastmod>${escapeXml(item.lastmod)}</lastmod>`);
      }
      if (item.changefreq) {
        lines.push(`    <changefreq>${item.changefreq}</changefreq>`);
      }
      lines.push(`    <priority>${item.priority}</priority>`);
      lines.push(`  </url>`);
      return lines.join('\n');
    }),
    '</urlset>',
    '',
  ].join('\n');

  return new Response(body, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
};
