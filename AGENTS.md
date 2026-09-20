# AGENTS.md — reprise du vault Philo

> Point d'entrée pour un agent (ou un humain) qui reprend ce dépôt. À lire **avant** d'écrire
> quoi que ce soit dans le vault. Dernière révision : **2026-09-19**.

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

## État au 2026-09-19 et prochaine tâche

- Chantier en cours : **« un philosophe à la fois »** — creuser les fiches les plus centrales et les
  plus courtes, dans l'ordre de la file d'attente de [`PLAN.md`](./PLAN.md).
- Fait : **Platon** (109 → 126 lignes) et **Aristote** (80 → 141 lignes, commit `0824f58`).
- **Prochaine tâche : `Kant`** (40 renvois, 83 lignes) — protocole complet dans [`PLAN.md`](./PLAN.md),
  contrôle factuel des ajouts dans [`VERIFICATION.md`](./VERIFICATION.md).
- Trous connus à ne pas perdre de vue :
  - **Aristote** : les numéros Bekker de 7 citations et la phrase sur Hegel (point « substance
    devenue sujet ») n'ont **pas** été vérifiés en ligne ; audit `philo-verify` à faire.
  - `verify_links.py --bidirectional` signale **40 retours manquants**, tous antérieurs au
    2026-09-19 (surtout `E_Concepts/` et `B_Disciplines/` citant Kant, Rousseau, Schopenhauer,
    Epicure…). Chantier ouvert, non bloquant.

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
