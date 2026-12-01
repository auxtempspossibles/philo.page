import type { APIRoute } from 'astro';
import { CATEGORY_BY_KEY, GITHUB_REPO_URL, getVault } from '../../lib/vault';

export const GET: APIRoute = () => {
  const vault = getVault();
  const payload = {
    site: 'https://philo.page',
    repository: GITHUB_REPO_URL,
    generatedAt: new Date().toISOString(),
    stats: vault.stats,
    entries: vault.entries.map((e) => ({
      slug: e.slug,
      url: `https://philo.page${e.url}`,
      relPath: e.relPath,
      githubUrl: e.githubUrl,
      title: e.title,
      category: e.category,
      categoryLabel: CATEGORY_BY_KEY[e.category].label,
      verificationStatus: e.verificationStatus,
      lineCount: e.lineCount,
      wordCount: e.wordCount,
      outgoingCount: e.outgoingSlugs.length,
      backlinkCount: e.backlinkSlugs.length,
    })),
  };

  return new Response(JSON.stringify(payload, null, 2), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
};
