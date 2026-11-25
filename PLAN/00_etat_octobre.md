# 0. Où on est — en 6 lignes

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section). Texte inchangé.
> ⚠️ **Les chiffres de ce bloc sont périmés** (mesures de fin octobre). L'état mesuré du jour : [`../NOW.md`](../NOW.md).

- **137 fiches penseurs** (doublon `Kierkegaard` fusionné dans `Soren_Kierkegaard` le 2026-10-18 ;
  `Epictete`, `Seneque`, `Marc_Aurele` créées le 2026-10-19). Couverture structurelle
  (`coverage_report.py`) : **160 penseurs** (137 + 7 `F_Auteurs_Contemporains` + 16 figures des
  traditions), **85 œuvres**, **102 concepts** ; couverture œuvre ↔ penseur **83/160 (51 %)**.
  Verify : **407 fichiers, 7 216 liens, 0 cassé, 0 fuite**. Bidirectionnalité : **0 manquante**.
  La seule asymétrie penseur → penseur (`Shankara → Plotin`) n'est pas contrôlée par le script
  et reste **voulue**.
- **Session P1→P8 — concepts sous seuil (2026-10-20)** : 18 concepts remis au niveau de profondeur
  (`Angoissee` 75 l., `Conscience` 66, `Temps` 57, `Mort` 55, `Examen_de_vie` 56, `Beauté/Esthétique` 54,
  `Dignité de l'homme` 53, `Scepticisme` 67, `Observation` 51, `Réalisme des universaux` 56, `Augustinisme` 55,
  `Argument ontologique` 56, `Post-vérité` 48, `Maieutique` 56, `Utopie` 55, `Métarécit` 47, `Tolérance` 59,
  `Intellectualisme moral` 47, `Fides quaerens intellectum` 63) + l'œuvre *Critique de la faculté de juger* complétée
  (58 → 71 l.) ; `depth_metrics.py` : **55 → 37 concepts sous seuil**, 0 penseur, 0 œuvre.
- **Session N1→N3 « Angoisse existentielle » (2026-10-19)** : `Angoisse` est **séparé** en deux concepts —
  `Angoissee` reste la catégorie technique (vertige kierkegaardien, néant heideggérien, conscience de sa
  propre possibilité), `Angoisse_existentielle` (102 l.) est la **grille appliquée** : huit troubles existentiels,
  un par philosophe, avec son remède (Épicure, Épictète, Sénèque, Marc Aurèle, Schopenhauer, Kierkegaard,
  Sartre, Camus) et les limites de la comparaison. Au passage : **3 fiches stoïciennes** (Épictète 85 l.,
  Sénèque 93 l., Marc Aurèle 87 l.) et **4 œuvres stoïciennes** (70-73 l.) comblent les manques les plus visibles ;
  `depth_metrics.py` : **0 penseur, 0 œuvre sous seuil**, 55 concepts (inchangé).
- **Session d'approfondissement L1→L8 (2026-10-18)** : deux hubs réparés (Mill 87 l., Arendt 86 l.),
  7 œuvres enrichies (Méditations 70, Hume 76, Organon 67, Généalogie 65, Bauman 65, Baudrillard 70, Différend 71),
  12 concepts noyaux ≥ 45 l., Baudelaire 81 / Buber 80, quatre piliers A1 réécrits (République 85, Kant 85, Spinoza 82, Heidegger 82) ;
  `depth_metrics.py` : **sous seuil 113 → 89** (penseurs 14 → 9, œuvres 12 → 5), concepts 87 → 75.
- **Dettes éparses entièrement comblées (2026-10-16)** : Victor Cousin, Théodore Jouffroy,
  Jules Lequier (fiches ≥ 90 l. + retours du courant + liens thinker→thinker Ravaisson/Taine/Renouvier/Boutroux) ;
  `periode.md` de Chinoise et Indienne + retours dans les 6 fiches penseurs ;
  seconde passe d'enrichissement (Summa 72 l., Différend 64 l., Condition postmoderne 53 l.,
  citation fausse de la Summa retirée, coquilles du lot symbolisme corrigées) ;
  Pouvoir ↔ Hardt & Negri/Empire et Nature ↔ Aristote/Spinoza ;
  **conventions rétablies** : dossiers/fiches sans accents (Mystere, Litterature, Stephane_Mallarme,
  Guillaume_Bude, Pierre_de_la_Ramee), doublon Rêve→Reve fusionné.
- **Vérification factuelle terminée (P1 + P2 + P3)** : dernier item P3 (Zénon de Kition) vérifié
  contre Diogène Laërce VII (trad. Zévort) — « peinture » corrigée en **pourpre**, vente de la
  cargaison attestée, citations exactes posées. Voir `VERIFICATION_TODO.md`.
- **Dettes Bergson/Wiener comblées (2026-10-08)** : courants `05_XIXe_Siecle/Spiritualisme/` et `06_Xxe_Siecle/Cybernetique/`, concepts `Duree`/`Elan_vital`/`Intuition`, œuvres `Matiere_et_memoire_Bergson`/`Cybernetics_Wiener` — 7 fiches, retours posés dans 10 fiches existantes.
- Périodes `01`→`07` toutes remplies ; `01_Antiquite/periode.md` et les 3 courants neufs de `07` **commités** (B0 clos, `6242b6a`).
- **B1 clos** : B1.a commité (`31791cb`) ; B1.b commité (`f3fa1db`, 6 retours discipline→penseur).
- **P4 clos** (`8a75c73`) : les 12 manquances préexistantes traitées (Kant ×7, Schopenhauer ×2,
  Beauvoir, Thomas d'Aquin) ; notes `06_Xxe_Siecle/{plan,Axe2_Intro}.md` archivées dans `notes/`.
  **Graphe à z dette** (rouvert par K1/K2, refermé le 2026-10-08) — seule reste `Shankara→Plotin`, asymétrie **voulue**, ne jamais corriger.
- **Arbitrage §4 tranché (2026-10-05) : corpus d'abord.** La roadmap monétisation est **fusionnée
  et commitée** (`strategie/roadmap-monetisation.html`, `737aaf5`) mais **non adoptée** ; le worktree
  et la branche `feat/auto-20260930` sont supprimés.
- **K2 clos** (`dbbe3e0`, 2026-10-08) : les 9 concepts des 3 courants neufs de `07` sont fichés
  (`Différend`, `Modernite_liquide`, `Communs`, `Post-verite`, `Hyperobjet`, `Anthropocene`,
  `Performativite`, `Intersectionnalite`, `Heteronormativite`).
  **Dettes de liens K1/K2 corrigées (2026-10-08)** : les 6 retours concept→penseur manquants
  (Morton, Hardt & Negri, Lyotard ×2, Bauman, Baudrillard) sont posés ; le tour complet de
  bidirectionnalité ne remonte plus que `Shankara→Plotin` (voulue).
- **K4 fait (2026-10-08)** — profondeur du XXe : courant neuf
  `06_Xxe_Siecle/Philosophie_du_Langage/` (tournant linguistique, versants analytique et
  structuraliste, figures fichées) ; §III de `06_Xxe_Siecle/periode` complété et checklist soldée ;
  notes de dossier approfondies (Lacan 23→57 l., Derrida 22→51 l., Deleuze 20→45 l.) avec leurs retours.
  **Dettes Bergson/Wiener ✅ FAITES (2026-10-08)**. K3 est fait (6 fiches + Stiegler).
  **Dettes éparses ✅ COMBLÉES (2026-10-12)** : concepts `Pouvoir` et `Nature` ; fiche de tradition
  `A_Grege_Traditions/Moyen_Orientale/periode.md` (dette Said soldée) ; **Huelseley = Julian + Aldous Huxley**
  (orthographe confirmée, 2 fiches ≥ 85 l.) ; 4 penseurs du spiritualisme (Maine de Biran, Ravaisson,
  Lachelier, Boutroux). **Backlog restant : K6 (`D_Oeuvres`) et K5 (traditions).**
- **K1 COMPLET (2026-10-05)** — « Philo de la technique / IA » fait de bout en bout :
  - **lot 1** (5 fiches ≥ 85 l.) : Simondon 96 (`7aaa15b`, `f7df920`), Thalès 93 (`f7df920`),
    Héraclite 85 (`b6e34c0`), Parménide 85 (`180c078`), Empédocle 85 (`20852d6`).
  - **lot 2** : **Bergson** 98 l. (`227fba3`, + §IX de `05_XIXe_Siecle/` et 4 disciplines) ·
    **Norbert Wiener** 93 l. (`b82a808`, + §V de `06_Xxe_Siecle/`, IA/transhumanisme, 3 disciplines).
  - **lot 3 — les 7 concepts** (norme concept ~25-60 l.) : `Milieu_associe` 43 (`eb2d081`) ·
    `Surveillance` 50 (`d08f2e5`) · `Psychopouvoir` 46 (`59913ce`) · `Pharmakon` 53 (`7fb1f38`) ·
    `Alignement` 58 (`dc27c8f`) · `Arche` 59 + `Apeiron` 50 (`7e0283d`, les deux se citant).
  - Chaque fiche a posé ses **retours dans le même commit** (penseurs, hubs, périodes).
  - **Huelseley** reste **non fait** (orthographe à confirmer) ; **Haraway** renvoyée en K3.
- **§3 clos** (`69ccadd`) : style de liens **unifié sur la racine** — 493 liens convertis/réparés dans 89 fichiers via `scripts/unify_links_root.py` ; verify vert sur 2304 liens, bidirectionnalité à z dette (hors Shankara→Plotin, voulu).

---

