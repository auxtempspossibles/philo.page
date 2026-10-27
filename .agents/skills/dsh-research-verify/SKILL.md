---
name: dsh-research-verify
description: Systematic fact-checking and research for verifying content accuracy. Takes claims/topics, searches multiple authoritative sources with noise-filtered queries, cross-references findings, and produces structured verification reports with confidence scores. Use when verifying facts in notes, checking historical accuracy, validating citations, or researching a topic across trusted sources.
license: MIT
---

# DSH Research & Verify

A systematic research skill for fact-checking and content verification. Primary engine: **Ollama web search** (free account key) via the bundled `research.sh`; fallback to direct `curl` of authoritative sources when the API is unavailable.

## When to use

- Verifying facts in Obsidian notes (dates, names, quotes, concepts)
- Checking historical accuracy of claims
- Validating citations and attributions
- Cross-referencing information across authoritative sources
- Researching a topic before creating new notes

## Primary engine: Ollama web search (ALWAYS use this first)

The harness's built-in `web_search` tool routes to the provider configured in the
DSH profile; once the `dsh-web-search-ollama` provider is mounted there, the
built-in tool itself answers through Ollama. When working from this skill,
**prefer the bundled script** — it calls Ollama's hosted API directly and returns
clean, snippet-backed results:

```bash
# One call, clean results with snippets:
sh "<this skill directory>/research.sh" "Rousseau volonté générale contrat social définition" 5
```

- The API key is read from `$OLLAMA_API_KEY`, falling back to the value exported
  in `~/.zshrc`. A free key is created at ollama.com (account settings).
- `max_results` is capped at 10 by the API (default 5).
- Each result: `- [title](url)` + a snippet — cite the URLs as markdown links.

Run **one search per claim-batch**, then verify specifics with direct fetches
(Step 3) when a snippet is too thin. Never trust a single snippet: a factual
claim is confirmed only when ≥2 independent sources agree.

## Core principle: Noise-filtered research

1. **Query design**: keep queries specific and claim-shaped (`<topic> <fact>`, quoted phrases for exact wording)
2. **Multi-source verification**: Never trust a single source; require at least 2 independent confirmations for factual claims
3. **Structured output**: Every verification produces a report with confidence levels

## Workflow

### Step 1 — Parse the claim(s)

Break down the content to verify into discrete, testable claims:

```
Claim 1: "Rousseau was born June 28, 1712 in Geneva"
Claim 2: "He sent his five children to the Enfants-Trouvés hospice"
Claim 3: "Kant skipped his daily walks after reading Émile"
...
```

### Step 2 — Search with Ollama (primary) or filtered queries (fallback)

**First choice — the bundled script** (clean results, snippets included):

```bash
sh "<this skill directory>/research.sh" "<topic + specific fact>" 5
```

If the API is unreachable (no key, network down), fall back to the built-in
`web_search` tool or generic queries with these noise-reducing patterns:

| Priority | Pattern | Example |
|----------|---------|---------|
| 1 | `site:stanford.edu <topic>` | `site:plato.stanford.edu Rousseau general will` |
| 2 | `site:wikipedia.org <topic> <specific fact>` | `site:en.wikipedia.org Rousseau children hospice` |
| 3 | `site:britannica.com <topic>` | `site:britannica.com Jean-Jacques Rousseau` |
| 4 | `site:iep.utm.edu <topic>` | `site:iep.utm.edu Rousseau` |
| 5 | `<specific fact> "exact phrase"` | `Rousseau "Enfants-Trouvés" children number` |
| 6 | Generic search (last resort) | `Rousseau five children Thérèse Levasseur` |

The DSH harness runs a native `dsh-web-search-ollama` provider in the
`~/.dsh/profiles/web/cordis.patch.yml` profile (`searchProvider: ollama`), so the
built-in `web_search` tool itself answers through the same Ollama API once DSH
restarts with the updated patch.

### Step 3 — Fetch key pages directly

When a promising source is found, fetch the full page:

```bash
curl -sL "https://en.wikipedia.org/wiki/Jean-Jacques_Rousseau" \
  | grep -oiE '(born|death|child|wife|hospice|walk|Kant|Emile)[^<]{0,300}' \
  | head -20
```

For cleaner Markdown than raw `curl`, use your built-in web fetch tool when
you have one; it returns the page as Markdown with links extracted.

Built-in web fetch **fails on x.com and twitter.com** (it returns a 404 route
error). For an X/Twitter post, use the `ego-browser` skill instead: it drives a
logged-in Chromium and returns the post text, author, date, and thread. It is
also the fallback for any page that blocks plain HTTP fetching, and for paywalled
or JavaScript-rendered sources.

### Step 4 — Cross-reference and score

For each claim, assign a confidence level:

| Score | Label | Meaning |
|-------|-------|---------|
| ✅✅ | Confirmed | ≥2 independent authoritative sources agree |
| ✅ | Plausible | 1 strong source + consistent with general knowledge |
| ⚠️ | Unverified | No direct confirmation; internally consistent only |
| ❌ | Contradicted | Sources disagree or contradict the claim |
| ❓ | Ambiguous | Sources exist but are unclear or conflicting |

### Step 5 — Produce verification report

Output a structured report:

```markdown
# Verification Report: <Topic>

## Summary
- Claims verified: X/Y
- Confirmed: ✅✅ A, B, C
- Plausible: ✅ D, E
- Unverified: ⚠️ F
- Contradicted: ❌ G
- Ambiguous: ❓ H

## Detailed Findings

### Claim 1: "<claim text>"
- **Status**: ✅✅ Confirmed
- **Sources**: 
  - Wikipedia: "..."
  - Stanford Encyclopedia: "..."
- **Notes**: ...

### Claim 2: "<claim text>"
- **Status**: ⚠️ Unverified
- **Sources**: None found directly
- **Notes**: Consistent with general knowledge but no direct source. Suggest adding a citation.

...

## Recommendations
1. [ ] Fix: <specific issue>
2. [ ] Add citation for: <claim>
3. [ ] Verify: <ambiguous claim>
```

## Best practices

### Query design tips
- Use exact phrases in quotes for specific claims: `"sent his children to the hospice"`
- Combine topic + specific detail: `Rousseau "Enfants-Trouvés" number children`
- Use French queries for French sources: `Rousseau enfants hospice nombre`
- Add year/context to disambiguate: `Rousseau 1762 Emile condemnation Paris`

### Source hierarchy (trust order)
1. Stanford Encyclopedia of Philosophy (plato.stanford.edu) — peer-reviewed philosophy
2. Internet Encyclopedia of Philosophy (iep.utm.edu) — peer-reviewed philosophy
3. Britannica — editorially reviewed reference
4. Wikipedia — good for overview, verify claims against primary sources
5. Academic books/papers (via Google Scholar patterns)
6. General websites — lowest priority

### Handling noisy search results
If `web_search` returns spam:
1. Try more specific queries with site filters
2. Use `curl` to directly fetch known-good URLs
3. Fall back to French-language sources if English is noisy
4. Use the vault's own existing citations as starting points

## Integration with Obsidian vaults

When verifying notes in an Obsidian vault:
1. Read the note first to understand context
2. Identify claims that need external verification (dates, quotes, attributions)
3. Run the research workflow above
4. Return findings in a format ready for direct insertion into the note
5. Suggest specific edits with line numbers

## Example usage

```
User: "Verify the Rousseau biography section"

Agent reads C_Philosophes/Jean_Jacques_Rousseau.md
→ Extracts 12 biographical claims
→ Runs noise-filtered searches for each
→ Produces verification report with confidence scores
→ Suggests specific edits to improve accuracy
```
