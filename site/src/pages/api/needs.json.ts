import type { APIRoute } from 'astro';
import { GITHUB_REPO_URL, getVault } from '../../lib/vault';

export const GET: APIRoute = () => {
  const vault = getVault();

  // Thinkers with no linked work in D_Oeuvres
  const thinkers = [
    ...vault.byCategory.philosophes,
    ...vault.byCategory.contemporains,
  ];

  const thinkersWithoutWorks = thinkers
    .filter((t) => {
      const linkedWorks = [...t.outgoingSlugs, ...t.backlinkSlugs].filter((s) =>
        s.startsWith('D_Oeuvres/')
      );
      return linkedWorks.length === 0;
    })
    .map((t) => ({
      title: t.title,
      slug: t.slug,
      url: `https://philo.page${t.url}`,
      githubUrl: t.githubUrl,
      lineCount: t.lineCount,
      backlinkCount: t.backlinkSlugs.length,
    }))
    .sort((a, b) => b.backlinkCount - a.backlinkCount);

  // Shortest philosopher profiles (< 100 lines)
  const shortProfiles = thinkers
    .filter((t) => t.lineCount < 100)
    .map((t) => ({
      title: t.title,
      slug: t.slug,
      url: `https://philo.page${t.url}`,
      githubUrl: t.githubUrl,
      lineCount: t.lineCount,
      backlinkCount: t.backlinkSlugs.length,
    }))
    .sort((a, b) => a.lineCount - b.lineCount);

  const payload = {
    protocol: 'https://philo.page/contribuer/',
    repository: GITHUB_REPO_URL,
    qualityGate: 'python3 scripts/quality_gate.py',
    generatedAt: new Date().toISOString(),
    summary: {
      thinkersWithoutLinkedWork: thinkersWithoutWorks.length,
      shortThinkerProfilesUnder100Lines: shortProfiles.length,
    },
    thinkersWithoutWorks,
    shortProfiles,
  };

  return new Response(JSON.stringify(payload, null, 2), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
};
