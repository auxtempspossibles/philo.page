import type { APIRoute } from 'astro';
import { getVault } from '../../lib/vault';
import { computeFootprint } from '../../lib/empreinte';

export const GET: APIRoute = () => {
  const vault = getVault();
  const report = computeFootprint(vault);

  const payload = {
    name: 'Empreinte philo.page',
    version: report.version,
    method: report.method,
    generatedAt: report.generatedAt,
    totalEntries: report.totalEntries,
    summaries: report.summaries,
    entries: report.entries,
  };

  return new Response(JSON.stringify(payload, null, 2), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
};
