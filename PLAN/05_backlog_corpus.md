# 5. BACKLOG CORPUS — si la réponse est « corpus d'abord »

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Par rendement, pas par ordre chronologique. Chaque lot = un commit, `verify_links.py` vert avant.

| | Lot | Contenu | Pourquoi ce rang |
|---|---|---|---|
| **K1** ★★★★★ ✅ *fait (2026-10-05)* | **Philo de la technique / IA** | Fiches penseurs : ✅ **Simondon** 96 l. (`7aaa15b`, `f7df920`) · ✅ **Bergson** 98 l. (`227fba3`) · ✅ **Norbert Wiener** 93 l. (`b82a808`) · ⬜ **Huelseley** *(orthographe à confirmer)* · Haraway en K3. Concepts : ✅ `Alignement` (`dc27c8f`), `Pharmakon` (`7fb1f38`), `Psychopouvoir` (`59913ce`), `Surveillance` (`d08f2e5`), `Milieu_associe` (`eb2d081`), ✅ en prime `Arche` + `Apeiron` (`7e0283d`). **Hors lot, faits avec K1** : les 4 pré-socratiques rapatriés en `C_Philosophes/` (Thalès 93, Héraclite 85, Parménide 85, Empédocle 85). | C'est le **seul** lot qui sert les deux directions (corpus **et** avenue 1). Simondon/Bergson manquent aussi côté `05`/`06` → double valeur de liaison |
| **K2** ★★★★ | **Concepts des 3 courants neufs** | `Différend`, `Modernite_liquide`, `Communs`, `Hyperobjet`, `Anthropocene`, `Performativite`, `Intersectionnalite`, `Heteronormativite`, `Post_verite` | **Coût quasi nul** : ces termes sont **déjà nommés** dans les tableaux « Concepts clés » des fiches de courant, mais ne sont pas fichés. 9 fiches, 9 retours, et les courants cessent d'être des impasses |
| **K3** ★★★★ ✅ *fait (2026-10-08)* | **`F_Auteurs_Contemporains/`** | ✅ **Haraway** 85 l., ✅ **Césaire** 87 l., ✅ **Mbembe** 85 l., ✅ **Said** 86 l., ✅ **Nussbaum** 88 l., ✅ **Sloterdijk** 85 l. ; ✅ **Stiegler** 77→113 l. ; retours posés dans 19 fiches | Dossier le plus creux de l'arborescence `README` après les traditions. Haraway est à la charnière Genre + Écologie + Technique → la plus forte densité de liens |
| **K4** ★★★ ✅ *fait (2026-10-08)* | **`06_Xxe_Siecle/` profondeur** | ✅ courant `Philosophie_du_Langage/` créé (tournant linguistique : Russell, Wittgenstein + Lacan, Derrida, Deleuze) · ✅ §III de `periode.md` complété · ✅ checklist « À compléter » soldée · ✅ notes de dossier Lacan 23→57 l., Derrida 22→51 l., Deleuze 20→45 l. · `Axe2_Intro.md`/`plan.md` archivés dans `notes/` (P4) | Le XXe est le siècle le plus pauvre en courants au regard des 40 fiches penseurs concernées |
| **K5** ★★ | **Traditions non-occidentales** | `Japonaise/` (Watsuji, Dōgen), `Hébraïque/` (Buber, Levinas), `Islamique/` propre (≠ `Moyen_Orientale`), préscolombienne ; concept `ubuntu` | Vrai creux, **mais hors cible** du marché francophone visé par la stratégie. À faire pour l'objectif « base liée », pas pour vendre |
| **K6** ★★ | **`D_Oeuvres/` 14 → 20** | `Second_Sexe_Beauvoir`, `Etre_et_Neant_Sartre`, `La_Societe_du_spectacle_Debord`, `Technique_et_temps_Simondon`, `Capital_Livre_I_Marx` (tome déjà cité), `L_Avenir_d_une_illusion_Freud` ⚠️ *Freud non fiché → créer la fiche penseur d'abord* | Suit `D_Oeuvres/_TEMPLATE.md` **à la lettre** ; retours `**Œuvre** →` obligatoires dans les fiches penseurs |

### Règles transversales (rappel dur, hérité de P1/P3/P7)

- **Ne JAMAIS** créer un lien vers un concept/fiche/œuvre **non listé par `ls`**. Un lien vers
  `E_Concepts/Nature/` → **cassé**, même si la note de Latour le réclame en « À relier absolument ».
  Ficher d'abord, lier ensuite.
- **Pas d'accents** dans les noms de dossiers/fichiers. `Heteronormativite`, pas `Hétéronormativité`.
- **Un lien = réciproque** pour les hubs (concepts, disciplines, périodes, courants).
  Entre penseurs : **asymétrie assumée** (décision 2026-09-11) — ne pas inventer de contrepartie.
- **Zéro création de fiche isolée** : une fiche neuve pose ses retours dans le même commit.
- **Profondeur plancher : 85 lignes.** Enrichir « au fil de l'eau », pas en atelier dédié.
- **Mettre à jour `TODO.md`** à chaque coche + la ligne « Dernière mise à jour » en tête.

---

