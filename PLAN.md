# PLAN — Philo

## État (2026-09-15)
- Phase 1 & 2 : fait (commits `198bbb5`, `db03088`).
- Batch 1 (8 fiches 43-52) : fait (`41e5b71`).
- Batch 2 (10 fiches 54-57) : fait (`8d75dd4`, TODO `4c0831e`).
- **Batch 3 (29 fiches 57-79) : FAIT — liens corrigés, Hubs+Concepts ajoutés, toutes ≥ 85 lignes.**
- **Batch 5 (24 fiches courtes) : FAIT — sections `## Hubs` + `## Concepts associés` ajoutées, contenus amplifiés ; toutes passées de 49-53 à 50-65 lignes ; lien relatif Bauman corrigé en absolu, décès Merleau-Ponty réparé.**

## Modèles (FAIT — règle ABSOLUE)
- `~/.omp/agent/config.yml` modelRoles :
  - `default`, `task`, `vision`, `advisor` = `ollama-cloud/glm-5.3-flash`
  - `smol` = `lmstudio/qwen3.6-35b-a3b-mtp` (LM Studio 127.0.0.1:1234, local, gratuit, ctx 262k)
  - `plan`, `designer` = glm-5.2 ; `commit`, `tiny` = deepseek-v4-flash
- kimi-k2.7-code : **ZÉRO référence dans config.yml**. Interdit.
- Pattern retenu : glm-5.3-flash (Main) décompose + distribue + surveille ; qwen3.6 (smol) exécute les tâches mécaniques. **JAMAIS de batch de subagents sans accord explicite de Jean-Christophe.**
- Règle mémorisée dans `memory://root` (memory_summary.md).

## Batch 3 — ✅ TERMINÉ (liens fixés, Hubs+Concepts ajoutés, toutes ≥ 85 lignes)

## Batch 4 — ensuite (même protocole, glm+qwen, PAS de subagents sans accord)
- 29 fiches 49-53 lignes : Epicure, Berkeley, Rawls, Russell, Saint_Simon, Fourier, Diogene_de_Sinope, Foucault, Hannah_Arendt, Jean_Bodin, Merleau-Ponty, Pyrrhon, Thomas_Hobbes, Peirce, Renan, Habermas, Soren_Kierkegaard, Renouvier, Locke, Green, Soloviev, Wittgenstein, Bauman, Spencer, Husserl, Lyotard, Kuhn, Bakunin, William_James
- ✅ TERMINÉ (2026-09-16) — Top-up 5 fiches batch 1 < 80 : Bruni 57, Owen 70, Pomponazzi 73, Zenon_de_Kition 74, Schopenhauer 77

## Règles permanentes
- Ne JAMAIS lier un concept/fiche/œuvre non listé par `ls` (concepts inexistants = ne pas créer).
- Liens : `[[C_Philosophes/Nom|Nom]]`, `[[0X_<Periode>/periode|<Periode>]]`, `[[E_Concepts/<C>/<C>|<C>]]`, `[[B_Disciplines/<D>/<D>|<D>]]` — chemins absolus vault, jamais `../../`.
- Pas d'accents dans les noms de dossiers ; commit chaque batch ; TODO.md à jour.
- Vérification obligatoire : `scripts/verify_links.py` avant tout commit.
- Le disque est la seule preuve — vérifier chaque livrable (grep liens + `[ -e ]`).