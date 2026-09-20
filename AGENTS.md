# AGENTS.md — reprise du vault Philo

> Point d'entrée pour un agent (ou un humain) qui reprend ce dépôt. À lire **avant** d'écrire
> quoi que ce soit dans le vault. Dernière révision : **2026-09-20** (soir — ajout §« Cadence de batches »).

## Ce qu'est ce dépôt

Un **vault de connaissance philosophique** (Obsidian, liens inter-fiches `[[ ]]`) : ~96 fiches penseurs,
des fiches de période, de courant, de discipline, d'œuvre et de concept. Ce n'est pas un projet
logiciel : les « livrables » sont des fiches Markdown **reliées entre elles** et **sourcées**.

## Ordre de lecture au démarrage

| Fichier | Rôle |
|---|---|
| [`README.md`](./README.md) | Arborescence et conventions de nommage |
| [`TODO.md`](./TODO.md) | **Source de vérité** : avancement, historique, priorités |
| [`PLAN.md`](./PLAN.md) | Chantier en cours, file d'attente, structure cible d'une fiche, checklist de sortie |
| [`VERIFICATION.md`](./VERIFICATION.md) | Comment vérifier les faits et chercher en ligne (sources, pièges connus) |
| `C_Philosophes/_TEMPLATE.md` | Gabarit de fiche + taxonomie des quatre relations |
| `C_Philosophes/Platon.md`, `C_Philosophes/Aristote.md` | Modèles d'une fiche **creusée** (référence de fait) |

## Commandes utiles

```bash
python3 scripts/verify_links.py                      # liens cassés + fuites wiki/
python3 scripts/verify_links.py --bidirectional      # retours manquants côté hubs
python3 scripts/verify_links.py --bidirectional D_Oeuvres   # périmètre restreint
python3 scripts/rank_philosophes.py --max-lines 100  # file d'attente (centralité × taille)
wc -l C_Philosophes/<Fiche>.md                       # taille d'une fiche
```

## Règles non négociables

1. **Ne jamais créer ni lier une fiche qui n'existe pas** — vérifier avec `ls` avant d'écrire un
   lien ; un lien vers une cible absente casse `verify_links.py`.
2. **Bidirectionnalité des hubs** : tout `hub → penseur` (concept, discipline, période, œuvre) exige
   le retour dans la fiche penseur. L'asymétrie **entre penseurs** est voulue : ne pas inventer de
   réciproque.
3. **Nommage** : pas d'accents dans les noms de dossiers, `camelCase`/`_`, ordre alphabétique.
4. **Sourcer ou se taire** : chaque date, citation et attribution a un statut explicite — attesté
   (référence Bekker/Stephanus/§), rapporté (`(attribué, <source>)`) ou non vérifié. Voir
   [`VERIFICATION.md`](./VERIFICATION.md).
5. **Ne pas inventer d'histoire** : une relation d'influence sans source ne s'écrit pas.
6. **Le disque est la seule preuve** : mesurer (`wc -l`, `verify_links.py`, `[ -e ]`) avant
   d'annoncer un résultat.
7. **Pas de batch de subagents sans accord explicite de Jean-Christophe.**
8. **Vérifier en ligne quand on ajoute du factuel** : les numéros Bekker, les chronologies et les
   attributions de citations se contrôlent (Perseus, SEP, Britannica, Wikisource) — cf.
   [`VERIFICATION.md`](./VERIFICATION.md).

## État au 2026-09-20 (soir) et prochaine tâche

- Chantier en cours : **« un philosophe à la fois »** — creuser les fiches les plus centrales et les
  plus courtes, dans l'ordre de la file d'attente de [`PLAN.md`](./PLAN.md).
- Fait depuis la dernière révision : **15 creusements** en 2 vagues —
  - Vague 1 (2026-09-19 → 2026-09-20, branche parente `feat/auto-20260919-135239c6`) : Kant, Aristote,
    Descartes, Platon, Hegel, Hume, Marx, Heidegger, Nietzsche, Hobbes, Augustin, Rousseau, Spinoza,
    Thomas d'Aquin, Husserl, Locke, Kierkegaard, Leibniz, Socrate.
  - Vague 2 (2026-09-20, branche `feat/auto-20260920-e05c586e`, ce batch) : **Sartre, Montaigne,
    Comte, Mill, Wittgenstein** — 6 commits (`08793d1`, `6ed4457`, `6d350c9`, `4d2df63`, `3363c31`,
    docs `fbdfe89`).
- Reste à creuser (par ordre de centralité, dans cette branche) : Socrate (18 renvois, déjà creusé en
  branche parente — cherry-pick possible), Leibniz (12, idem), Anselme (11, 84 lignes — gain rapide).
- Trous connus à ne pas perdre de vue :
  - **Aristote** : les numéros Bekker de 7 citations et la phrase sur Hegel (« substance devenue
    sujet ») n'ont **pas** été vérifiés en ligne ; audit `philo-verify` à faire.
  - `verify_links.py --bidirectional` signale des retours manquants côté hubs `E_Concepts/` et
    `B_Disciplines/` (vivier des fiches courtes). Chantier ouvert, non bloquant.
  - 5 corrections factuelles notées dans le batch du 2026-09-20 (détails dans `TODO.md`) — décès
    Montaigne, naissance Sartre, Manchester vs Wuppertal (Wittgenstein), œuvre fictive supprimée,
    Berlin/Mill (liberté positive/négative).

## Cadence de batches (depuis 2026-09-20)

L'orchestration tourne en **batches** plutôt qu'en continu. Pattern observé :

- **Une session orchestrateur `mavis`** = un **worktree jetable** (branche `feat/auto-YYYYMMDD-<hash>`)
  + **N workers en parallèle** (typiquement 5) qui creusent chacun une fiche.
- Chaque worker :
  1. Lit sa cible + le gabarit (`_TEMPLATE.md`) + `PLAN.md` (protocole) ;
  2. Creuse la fiche (12-13 idées clés, `## Postérité / Héritage`, `## Hubs`, `## Concepts`,
     citations sourcées) ;
  3. `verify_links.py` puis `verify_links.py --bidirectional <sa fiche>` ;
  4. Commit en français avec chiffres.
  - **Strict out-of-scope worker** : ne modifie **que** sa fiche cible ; ne touche **jamais**
    `TODO.md`/`PLAN.md`/hubs ; ne crée aucune fiche.
- L'orchestrateur fait **un seul commit docs** à la fin (consolidation `TODO.md` + `PLAN.md`) pour
  éviter les conflits entre N docs en parallèle.
- À la fin : fermer le worktree (`git worktree remove`) ; la branche reste en refs git, à merger
  sur `main` quand voulu.

**Pourquoi ce pattern** : le sequential bottleneck de `verify_links.py` + le risque de conflits git
sur des hubs partagés favorisent la séparation worker/parent. Les 5 commits sont linéaires sur la
branche, le commit docs vient en dernier.

**Limites** : un worker qui rate son commit laisse un trou dans la branche ; les retours
bidirectionnels sont omis pour éviter les conflits inter-workers (à poser dans un commit de cleanup
ultérieur si besoin).

## Commit

- Un creusement = **un commit**, message en français, avec les chiffres (lignes avant/après,
  citations, liens) et l'état de `verify_links`.
- Reporter le hash dans `TODO.md`, et mettre à jour la file d'attente de `PLAN.md`.
- L'historique de ce dépôt est **linéaire sur `main`** (pas de remote) : continuer ainsi, sauf
  demande explicite.

## Note d'environnement

`.agents/`, `.claude/`, `.copilot/`, `.obsidian/`, `.opencode/` sont **hors dépôt** (`.gitignore`) :
des outils peuvent y vivre (dont le skill `philo-verify`), mais ils ne sont pas versionnés — les
documents ci-dessus sont autoportants.
