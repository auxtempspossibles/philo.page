import type { APIRoute } from 'astro';
import { CATEGORY_BY_KEY, getVault } from '../lib/vault';

export const GET: APIRoute = () => {
  const vault = getVault();
  const payload = vault.entries.map((e) => ({
    title: e.title,
    url: e.url,
    category: e.category,
    categoryLabel: CATEGORY_BY_KEY[e.category].shortLabel,
    excerpt: e.excerpt,
  }));

  return new Response(JSON.stringify(payload), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
};
