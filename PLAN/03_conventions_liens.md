# 3. PIÈGE N°1 DE LA SAISON — les deux conventions de liens ✅ RÉSOLU (2026-10-05, `69ccadd`)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Décision (a) appliquée : unification sur le style RACINE.** Via `scripts/unify_links_root.py`
(conversion **sémantique** : chaque cible relative est résolue vers le chemin réel depuis la racine,
l'alias `|` et l'échappement `\|` préservés) : **340 liens `[[../../X]]` → `[[X]]` dans 72 fichiers**,
**153 liens markdown `.md` → sans suffixe dans 17 fichiers**, et 56 patrons cassés `[`x.md`](y)` réparés.
`C_Philosophes/Abelard.md` : simple reformatage de tableau (Obsidian), contenu intact.
Vérifications : `verify_links.py` **0 lien cassé** sur 2304 liens · bidirectionnalité **OK** (07, B_Disciplines, tour complet à z dette hors Shankara→Plotin, asymétrie voulue).

> Historique du piège (pour mémoire) : le dépôt a eu **deux** syntaxes, et `verify_links.py` accepte
> les deux (il essaie « depuis la racine », puis « relatif au fichier »). Un lien `../../` écrivait
> donc **vert** mais pouvait être **mort dans le graphe Obsidian** — le script n'est pas Obsidian.

~~| Style | Syntaxe | Résout | Utilisé par |~~ (obsolète — tout est en racine)

---

