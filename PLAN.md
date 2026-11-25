# PLAN — Philo

> **Ce fichier = le plan d'exécution en cours.** `TODO.md` reste la source de vérité
> de l'avancement global ; `PLAN.md` dit **quoi faire maintenant**, dans quel ordre,
> avec les critères de sortie. Un agent qui arrive ici ne devrait avoir à rien deviner.
>
> Maj : **2026-11-15** · état vérifié sur disque (`verify_links.py` : **423 fichiers, 7 688 liens,
> 0 cassé, 0 fuite `wiki/`** ; `--bidirectional` : **0 manquante** ; `depth_metrics.py` : **0 sous seuil** ;
> `citation_check.py` : 0 erreur, 0 avertissement ; `artifact_check.py` : 0 ; `coverage_report.py` :
> 91/168 penseurs avec œuvre, 104/104 concepts avec œuvre)
>
> **▶ Reprise 2026-11-05 :** git resynchronisé avec GitHub (`bfecd9c` n'avait jamais été poussé ;
> `INDEX.md` régénéré), 2 worktrees périmés retirés, 3 branches `feat/auto-*` mergées supprimées,
> convention de fin de session clarifiée (§ « Cadence de batches »). **Série S1 relancée** :
> 2 œuvres créées (`b5f7fff` Saint-Simon *Nouveau Christianisme* ; `2c30155` Taine *Les Origines
> de la France contemporaine*) — **12 citations collationnées** sur les textes primaires.
> Couverture œuvre ↔ penseur **48 % → 51 %**. Suites : 7 œuvres (§18.5.2).
>
> **▶ Reprise 2026-11-09 :** concept **`Nihilisme`** créé (`b52ceec`) — `E_Concepts/Nihilisme/`
> (115 l.), généalogie Jacobi → nihilisme russe → Nietzsche → Heidegger → Vattimo → Camus,
> **6 citations collationnées**, **11 fiches receveuses** (9 penseurs + `Neant` + la *Généalogie
> de la morale*). `quality_gate.py` → **PORTE OUVERTE** ; 413 fichiers / 7 379 liens / 0 cassé ;
> couverture concept ↔ œuvre **103/103 (100 %)**. Journal complet dans `TODO.md`.
>
> **▶ Reprise 2026-11-10 :** concept **`Généalogie`** créé (`eca8c3c`) — `E_Concepts/Genealogie/`
> (114 l.), du mot grec (γενεαλογία ; Platon, *Cratyle* 396c) à Nietzsche (1887) et à Foucault
> (1971 ; *Surveiller et punir*, 1975), **6 citations collationnées**, **5 fiches receveuses**
> (Nietzsche, Foucault, `Methode`, la *Généalogie de la morale*, *Surveiller et punir*).
> `quality_gate.py` → **PORTE OUVERTE** ; 414 fichiers / 7 402 liens / 0 cassé ; couverture
> concept ↔ œuvre **104/104 (100 %)**. Journal complet dans `TODO.md`.
>
> **▶ Reprise 2026-11-15 :** fiche d'œuvre ***L'Essence du christianisme*** (Feuerbach, 1841)
> **fusionnée** — `D_Oeuvres/Essence_du_christianisme_Feuerbach/` (**148 l.**, **22 citations
> collationnées mot à mot** sur la traduction française de 1864, Joseph Roy ; transcription
> Wikisource **proofread**, offset `folio = scan − 11`). Deux sessions concurrentes avaient créé
> chacune leur fiche du même ouvrage : elles ont été **fusionnées en une seule**, les **22 citations
> revérifiées mot à mot** après fusion (22/22 uniques ; deux chevauchent une charnière de page).
> Couverture œuvre ↔ penseur **91/168 (54 %)**. Détail : **§28**. Reste 4 œuvres de S1.
>
> **▶ Reprise 2026-11-14 :** fiche **`Noam Chomsky`** créée (130 l.) — 19 des 20 noms du
> « top 20 » de Charles Murray étaient déjà fichés, Chomsky était le seul absent.
> **9 citations collationnées** (*Syntactic Structures* 1957 p. 15, deux passages ; revue de
> Skinner 1959 ; *The Responsibility of Intellectuals* 1967 ; *Notes on Anarchism* 1970 ; débat
> Foucault 1971, deux passages ; préface Faurisson 1980 ; « What Makes Mainstream Media
> Mainstream » 1997) + 1 reproduite par l'IEP. **10 fiches receveuses** : 6 hubs (06,
> Philosophie analytique, Philosophie du langage, Logique, Philosophie de l'esprit, Philosophie
> politique) et 4 concepts (Langage, Idée innée, Tabula rasa, Liberté). **Effet de bord traité** :
> `Tabula_Rasa` contenait un corps corrompu (traduction automatique) — réécrit en français.
> `quality_gate.py` → **PORTE OUVERTE** ; 418 fichiers / 7 542 liens / 0 cassé ; profondeur 0 ;
> citations 0/0 ; artefacts 0 ; `INDEX.md` 693 l. ; couverture œuvre ↔ penseur **88/166 (53 %)**.
> **Suite naturelle** : œuvre *Syntactic Structures* (1957) ou *Manufacturing Consent* (1988).
>
> **▶ Reprise 2026-10-29 (voir §18) :** la « dette de revue » annoncée n'était plus celle du disque.
> Les 5 fiches portaient déjà un pied `Fact-check : 2026-09-23` ; c'est la fusion `5ce4129` qui avait
> réinjecté 88 sections non sourcées dans 37 fiches, dont **4 contredisant la revue** (Galilee,
> Machiavel, Feuerbach, Plotin) et **11 pieds dupliqués**. Réparé le 2026-10-29 (`943bb61`, `21a2009`,
> `2af8e51`, `0fbcfe5`, `db4d37a`, `ab220e8`, `c091d5c`, `2996136`) ; **37/37 fiches auditées**
> (§18.4) — **24 corrigées, 13 conformes**. **Spot-check des pieds `2026-09-23` fait le 31-10**
> (`b0bd5c5`, `b9c9bd8`) : **18 citations collationnées** (Machiavel 12/12, Taine 2, Fichte 3,
> Galilee 1, Feuerbach 0). Prochaine étape : série **S1→S3** des œuvres (§18.5.2).

---

## 0. Où on est — en 6 lignes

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

## 1. BLOCKER B0 — sécuriser avant tout ✅ CLOS (2026-10-03, `6242b6a` + `c314fdb` + `295c1ee`)

**Ne rien écrire d'autre avant d'avoir fait ça.** 7 fichiers de travail réel sont non protégés.

```bash
cd ~/Philo
python3 scripts/verify_links.py                 # doit dire « LIENS CASSÉS : AUCUN ✓ »
git add 01_Antiquite/periode.md 07_Contemporain/ B_Disciplines/Ethique/Ethique.md
git commit -m "Courants XXIe : 01_Antiquite/periode + Postmodernisme/Ecologie_Politique/Genre_et_Critique + section Bioéthique (Ethique)"
git add TODO.md && git commit -m "TODO: état 2026-09-30 (courants XXIe, Bioéthique)"
```

> ✅ **`.worktrees/` est gitignoré** (`.gitignore`, ligne 24-25 — depuis `6242b6a` le 30-09) : le point de
> vigilance est **levé**, la consigne « ajouter une ligne au `.gitignore` » est obsolète. Ce qui reste
> à surveiller : ne pas commiter un worktree par accident — `git status --short` ne doit montrer que
> `.DS_Store` (ignoré).

**Sortie de B0** : `git status --short` ne montre plus que `.worktrees/` (ou rien après le fix gitignore).

---

## 2. BLOCKER B1 — refermer le maillage des courants neufs ✅ CLOS (2026-10-05)

> **B1.a commité (`31791cb`) · B1.b commité (`f3fa1db`).** `--bidirectional 07_Contemporain` OK,
> `--bidirectional B_Disciplines` OK. Ne restent que les 12 manquances préexistantes du §2.c,
> à traiter séparément ou à assumer en backlog. Les sections B1.a/B1.b ci-dessous sont conservées
> comme référence de format (lignes `**Courant** →` / `**Discipline** →`).

### B1.a — Les 20 retours penseur → courant (07)

Commande de vérité — **à relancer avant et après**, jamais se fier à la liste de tête :

```bash
python3 scripts/verify_links.py --bidirectional 07_Contemporain
```

| Fiche de courant cite | Il faut ajouter dans la fiche penseur |
|---|---|
| **Postmodernisme.md** → Lyotard, Bauman, Hardt_et_Negri, Foucault, Habermas, Sartre, Heidegger | ligne `**Courant**` |
| **Ecologie_Politique.md** → Latour, Morton, Foucault, Heidegger, Marx, Arendt | ligne `**Courant**` |
| **Genre_et_Critique.md** → Butler, Beauvoir, Arendt, Foucault, Hardt_et_Negri | ligne `**Courant**` |
| **IA_Transhumanisme.md** → Heidegger, Morton | ligne `**Courant**` |

**Format exact** (déjà utilisé dans `Nick_Bostrom.md:75`, `Hardt_et_Negri.md:63`) — coller sous la
ligne `## Hubs` / après `- **Période** →` :

```markdown
- **Courant** → [[07_Contemporain/Postmodernisme/Postmodernisme|Postmodernisme (courant)]].
```

Plusieurs courants sur une même ligne, séparés par ` · `. **Uniquement les courants qui citent
le penseur** — ne pas inventer de courant pour faire joli (`Foucault` : Postmodernisme + Écologie
politique + Genre ; `Sartre` : Postmodernisme seulement).

> ⚠️ **Lyotard et Bauman n'ont pas de section `## Hubs`** (fiches de 52-53 lignes, antérieures à
> P3 batch 3). Leur créer la section, **et** les porter ≥ 85 lignes pendant qu'on y est — sinon on
> rouvre la dette de profondeur. Titre de leur section : `## Œuvres majeureses` (coquille, corriger).

### B1.b — Les 5 retours discipline → penseur

```bash
python3 scripts/verify_links.py --bidirectional B_Disciplines
```

| Manque dans | Penseur | Où mettre le retour |
|---|---|---|
| `Ethique.md` (section Bioéthique) | **Bostrom, Morton** | ils ont déjà `## Hubs` → ajouter `- **Discipline** → [[B_Disciplines/Ethique/Ethique|Éthique]]` |
| `Ethique.md` | **Rousseau** | idem |
| `Epistemologie.md` | **Socrate** | ⚠️ le lien est dans `## Voir aussi` → **supprimer** ce lien plutôt que forcer un retour (règle : « Voir aussi » = unidirectionnel) |
| `Existentialisme.md` (B_Disciplines) | **Schopenhauer** | ⚠️ même cas : lien ligne 19 sous forme de « Voisin » dans le corps → soit **promouvoir** Schopenhauer en section « Penseurs », soit retirer |

### B1.c — 12 manquances **préexistantes** ✅ CLOS (`8a75c73`, 2026-10-05)

Traitées comme prévu : Kant ×7 (retours posés dans sa fiche — ligne `## Liens avec d'autres philosophes`
pour les Figures fichtéennes/kantiennes, ligne `**Œuvre**` pour Critique_Jugement, `## Concepts associés`
pour Raison/Téléologie), Schopenhauer ×2 (Courant 05 + lien `E_Concepts/Progres`), Beauvoir ×1
(Courant `06_Xxe_Siecle/Existentialisme`), Thomas d'Aquin ×1 (lien Scolastique dans Influences).
`06_Xxe_Siecle/{plan,Axe2_Intro}.md` archivés dans `notes/`. **Le graphe est à z dette.**
Ne subsiste que `Shankara→Plotin` : asymétrie **voulue** (règle du dépôt), à ne jamais « corriger ».

### Critère de sortie de B1

```bash
python3 scripts/verify_links.py                                  # LIENS CASSÉS : AUCUN ✓
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # OK ✓
python3 scripts/verify_links.py --bidirectional B_Disciplines     # OK ✓
git commit -am "B1: retours bidirectionnels courants XXIe + Ethique/Bioéthique"
```

---

## 3. PIÈGE N°1 DE LA SAISON — les deux conventions de liens ✅ RÉSOLU (2026-10-05, `69ccadd`)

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

## 4. ARBITRAGE — ✅ TRANCHÉ PAR JEAN-CHRISTOPHE le 2026-10-05 : **corpus d'abord**

La roadmap de monétisation est **fusionnée dans `main`** (`strategie/roadmap-monetisation.html`)
pour rester consultable, mais **non adoptée** : on continue l'enrichissement selon le §5.
Le worktree `feat-auto-20260930-b223ea72` est supprimé. Prochaine décision de lot : **P4**
(dette de liens, §2.c) **avant** K1. Si un jour la réponse devient « OUI, on adopte » :
(1) le corpus repasse en maintenance, (2) le livrable suivant est **une page de vente
« gouvernance morale de l'IA »** appuyée sur les fiches existantes (Bostrom, Stiegler, Latour,
Butler, Morton, Lyotard + `E_Concepts/Liberte`, `Intentionnalite`, `Moteur_immobile`),
(3) puis 100 entreprises cibles → 10 RDV → **1 mission facturée** comme seuil avant tout autre
investissement (pas de site, pas de logo, pas de Qualiopi avant).

---

## 5. BACKLOG CORPUS — si la réponse est « corpus d'abord »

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

## 6. Ce qu'on ne fait PAS

- **Pas de batch de subagents sans accord explicite de Jean-Christophe.** (règle mémorisée, non négociable)
- **Pas de nouveau style de fiche.** Toujours `_TEMPLATE.md` pour penseur, `D_Oeuvres/_TEMPLATE.md` pour œuvre.
- **Pas de modifs dans `.worktrees/*` en pensant que ça touche `main`** — c'est un autre arbre de travail, autre branche.
- **Pas d'`A_Grege_Traditions/` → `G_...`** : le nom est tel quel (dossier `A_` qui contient les traditions, pas une faute).
- **Pas de Qualiopi / site / logo** avant la première mission facturée.

---

## 7. Mémo technique

```bash
cd ~/Philo

# état du dépôt + conformité liens
git status --short
python3 scripts/verify_links.py                                  # gate principal
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # scope restreint au rapport,
                                                                  # graphe toujours global (ok)
python3 scripts/verify_links.py --bidirectional D_Oeuvres         # après un lot K6

# tour complet des manquances (17 lignes : le rapport CLI ne remonte que les hubs penseur)
python3 - <<'PY'
import os,sys,importlib.util
spec=importlib.util.spec_from_file_location("vl","scripts/verify_links.py")
vl=importlib.util.module_from_spec(spec); spec.loader.exec_module(vl)
files=vl.collect_md(vl.ROOTS); edges,*_=vl.build_graph(files)
miss=vl.check_bidirectional(edges,{os.path.relpath(f,os.getcwd()) for f in files})
print(len(miss)); [print(s,"->",d) for s,d in miss]
PY
```

**Worktree traité (2026-10-05)** : `strategie/roadmap-monetisation.html` fusionné dans `main`
(`737aaf5`), worktree `.worktrees/feat-auto-20260930-b223ea72` et branche `feat/auto-20260930-b223ea72`
**supprimés**. `.worktrees/` reste au `.gitignore` (d'autres worktrees peuvent exister plus tard).

---

## 8. Prochain agent — commence ici

1. `cd ~/Philo && git log --oneline -10 && git status --short` — dépôt propre au 2026-10-16.
   **Tout le backlog historique est clos** : B0/B1/P4/§3, K1→K6, profondeur thinker 42/42,
   dettes éparses (spiritualistes, traditions, œuvres courtes, Pouvoir/Nature), vérification
   factuelle P1+P2+P3, bidirectionnalité complète (58 retours), conventions sans accents rétablies.
2. **Il n'y a plus de lot en suspens.** Toute nouvelle tâche doit d'abord passer par ici :
   la décrire, la chiffrer (fiches, liens, retours), puis la committer lot par lot.
   Idées de suites possibles (aucune engagée) : **P9→P11 — les 37 concepts encore sous seuil**
   (les plus cités : `Theorie_des_Formes` 28/45, `Ignorance_socratique` 20/45, `Moteur_immobile` 20/45,
   `Scolastique` 27/45, `Intentionnalite` 26/45, `Nominalisme` 26/45, puis 23 concepts à 30 l.) ;
   fiches manquantes de second rang (Damiron, Paul Janet, Zhuangzi, Nagarjuna…) ; relecture croisée
   des fiches de courant.
   **Pas de batch de subagents sans accord explicite.**
3. Avant de créer une fiche : `ls C_Philosophes/ E_Concepts/ D_Oeuvres/` — ne jamais lier un nom non listé (`Ficher d'abord, lier ensuite`, §5).
4. Tenir §0 à jour ; `verify_links.py` vert + `--bidirectional` sur le(s) dossier(s) touché(s) avant chaque commit (les 5 zones principales sont actuellement à 0 manquance, hors `Shankara→Plotin`, voulue).

**Cette section se périmera : tenir §0 et §8 à jour à chaque blockage clos.**

---

## 9. APPROFONDISSEMENT — sélectif plutôt que massif (2026-10-16)

### 9.0 Règle directrice

L'objectif n'est plus de couvrir, c'est de **monter en qualité** sur un cœur de corpus. Donc : pas d'inflation uniforme. Une fiche de 20 lignes qui fait le travail n'a pas besoin de 80 lignes ; une œuvre fondatrice de 50 lignes aurait besoin d'un vrai développement. Le test n'est plus « atteint 85 lignes », c'est :

> Est-ce que ce niveau d'explication rend la position philosophique intelligible à un lecteur non-spécialiste, avec ses arguments, ses limites, ses dépassements et au moins une citation vérifiable ?

**Priorité d'ordre par rendement :**
1. **Œuvres majeures** : leur fiche est le point d'entrée le plus utilisé et le plus incomplet.
2. **Concepts à forte présence** : ceux déjà liés ≥ 8 fois — ils faient nœud dans le graphe.
3. **Concepts minces mais structurants** : les outils de la méthode (maïeutique, question socratique, examen de vie…).
4. **Penseurs récemment fichés qui sont déjà bien cités** (Arendt, Mill, Kierkegaard, Baudelaire…).
5. **Tout le reste** : reste tel quel sauf signal fort.

> **Ordre de lots :** un lot par PR/committer — jamais de gros lot transversal. Pas de batch de subagents sans accord explicite (§6).

### 9.1 Dette quantitative à traiter ( baseline du 2026-10-16 )

| Zone | Items | Profondeur cible | Exemples |
|---|---:|---|---|
| `D_Oeuvres/` (14 < 60 l.) | 14 | 70–90 l. pour l'essentiel ; 55–65 l. pour l'annexe | `Republique_Platon` (52), `Critique_Raison_Pure_Kant` (50), `Ethique_Spinoza` (49). |
| `C_Philosophes/` (19 < 85 l.) | 19 | ≥ 80 l. **seulement** pour Arendt, Mill, Kierkegaard, Baudelaire, Mallarmé, Rimbaud ; le reste vise ≥ 50 l. sérieux. | Lacan (44), Poe (44), Dogen (53), Newton (43)… |
| `E_Concepts/` (36 < 25 l.) | 36 | 40–55 l. pour les 12 concepts les plus cités et structurants ; 30–40 l. pour les 10 suivants ; le reste court mais honnête. | `Substance_ousia` (24), `Post-verite` (23), `Symbole` (18), `Mystere` (13), `Correspondance` (13), `Musique` (13). |
| Penseurs < 50 l. qui sont **peu cités** | 17 | Toucher au plus quand le travail contextuel de leur période passe — sinon laisser tel quel. | Dogen (53), Buber (69), Watsuji (56). |

### 9.2 Lots proposés — un lot = un commit

**A0 — Métrique de profondeur** (`scripts/depth_metrics.py`) ✅ ÉCRIT — tableau par zone, tri par citations
- Sortie un tableau `Zone | items sous seuil | lien moyen | cité par ≥ 8`. Permet de piloter sans compter à la main.
- Gate de sortie : verify_links vert + le script tourne.

**A1 — Les quatre œuvres piliers** (bi / 1)
- `Republique_Platon` (52 → 85+) : reconstituer le plan argumentatif des Livres I–X, citations (473c-d, 515a, 338c) vérifiées, lecteurs récents (Popper, Castoriadis).
- `Critique_Raison_Pure_Kant` (50 → 85+) : Esthétique + Analytique + dialectique ; citations édition (tr. Barni / Delbos).
- `Ethique_Spinoza` (49 → 75+) : l'ordre géométrique, `Deus sive Natura`, parallélisme l'esprit et le corps, les affects.
- `Etre_Temps_Heidegger` (55 → 80+) : De la question de l'être → l'analytique existentiale ; care, être-pour-la-mort, temporalité, chap. 29 §37.
- **Retours :** thinker + période + concepts liés ; citations à confirmer par une passe web si on en ajoute.
- Gate de sortie : verify_links vert + bidirectionnel sur `D_Oeuvres` pour ces 4.

**A2 — Les canoniques en rattrapage** (1 nbre / 2)
- 6 autres œuvres majeures : `Meditations_Descartes` (58) · `Essai_connaissance_Hume` (50) · `Organon_Aristote` (51) · `Critique_Jugement_Kant` (58 — déjà largement travaillé, complémentaire à A1) · `Genealogie_Morale_Nietzsche` (49) · `Modernite_liquide_Bauman` (50).
- Objectif : toutes à ≥ 70 l. avec d'abord structure + cit. + postérité ; pas de paraphrase sans gain.
- Gate de sortie : idem ; plus un tour du script depth_metrics pour confirmer ≤ 8 œuvres < 60 l.

**A3 — Concepts noyaux courts** (1 semaine ou 2)
- 12 concepts les plus cités et sous 25 l. : `Substance_ousia` (14), `Post-verite` (12), `Symbole` (8), `Mystere` (3 — à traiter avec Symbole + Musique comme groupe symbolisme), `Différend` (7), `Determinisme` (7), `Anthropocene` (7), `Maieutique` (7), `Intellectualisme_moral` (7), `Ignorance_socratique` (6), `Examen_de_vie` (6), `Simulacre` (5).
- Profondeur : articuler la délimitation (ce que le concept n'est pas), la dérivation de l'usage canonique, figures stacked par traditions, points de discorde.
- **Règle d'ordre :** `Mystere/Musique/Symbole/Correspondance` se traitent au même moment — ils viennent du même cluster.
- Gate de sortie : verify_links + bidirectionnel sur `E_Concepts` pour ces dossiers.

**A4 — Penseurs récents et traditions (seulement 6 fiche-sommet)**
- Arendt (49), Mill (45), Kierkegaard (45), Mallarmé (50), Rimbaud (51), Baudelaire (56) — viser 80+.
- Les avoir à ≤ 50 dans ce corpus est un problème réel car ils sont des hubs (Arendt 13×), Mill 13×.
- Pas de deepening sur les tradition peu citées à ce stade.
- Gate de sortie : verify_links ; cibles indicatives : 8 fiches < 50 l. restant (les autres sont de seconde rang).

**A5 — Retour concept → enseignement (only two directions)**
- Deux enrichissements croisés : (a) épochè, à expliquer au-delà d'husserl ; (b) discrimination de toutes les ivraies à l'ordre éthique ? − mieux : lorsque les concepts sont monolithiques, donne-t-elle un encadré de premier usage. Les deux se font en un lot et visent surtout à connecter.
- Gate de sortie : bidirectionnel complet mesuré (hors `Shankara → Plotin`, qui reste asymétrie voulue).
- **Arrêt possible ici** si l'objectif est d'arrêter à un corpus lisible.

**A6 — Démocratisation / publication**
- Pas avant A5. Décision ouverte : GitHub Pages / Obsidian Publish / export HTML.
- Critère : une personne extérieure navigue sans casses dans 3 parcours (Antiquité, esthétique, éthique).
- Ce lot ne touche pas au contenu.

**A7 — Métrique de validation**
- checklist publique dans `README.md` : 100 % des penseurs fondamentaux ≥ 85 l., ≥ 90 % des concepts centraux ≥ 40 l., ≥ 90 % des œuvres fondamentales ≥ 70 l., verify_links vert.
- Objectif : remonter tous les items en vert avant de déclarer « à jour » le 2026-10-20 environ.

### 9.3 Risques et ce que l'on ne fait pas

- On ne relit pas tout : la section 6 reste la règle — pas de batch massif.
- On corrige d'abord l'accessibilité plutôt que la couverture des nouveaux courants.
- On n'ajoute pas de nouvelles fiches thinkers ou oeuvres sauf pour fermer un lien cassé.
- On ne re-monte pas monétisation avant le lancement publié ; sinon la suite devient désordonnée.
- On garde un **critique de pilotage** : tout item sous seuil est un choix explicite tolérable s'il n'est cité que ≤ 4 fois et non fondamental.

### 9.4 Prochain pas immédiat

1. ✅ **A0** : `scripts/depth_metrics.py` écrit et testé.
2. ✅ **A1 commited** (`3e8ff7f`, 2026-10-16) : République 78 l., Critique raison pure 72 l., Éthique Spinoza 74 l., Être et Temps 75 l. — **cibles 80-85 non atteintes** et coquilles repérées ; finition renvoyée en **L8**.
3. ✅ **§10 exécuté** (L1→L8, 2026-10-18). Les suites envisagées sont A5 (concepts → enseignement), A6 (publication) et A7 (checklist `README`) ; aucune n'est engagée.


---

## 10. PLAN DE SESSION — lots L1→L8 (2026-10-18)

### 10.0 Constat de départ (vérifié sur disque)

- Dépôt **propre**, `HEAD = 3e8ff7f` (*A1 : quatre piliers*). `verify_links.py` : **332 fichiers, 4056 liens, 0 cassé, 0 fuite** ; bidirectionnalité à **z dette** (hors `Shankara→Plotin`, voulue).
- `depth_metrics.py` : **14 penseurs** sous seuil, **12 œuvres**, **87 concepts**.
- A1 est **partiel** : 72-78 lignes au lieu des 80-85 visés, et plusieurs coquilles de rédaction dans les quatre fiches (dont `Republique_Platon`).
- **Défauts de fond repérés** (priorité absolue car ce sont les fiches les plus citées) : `Hannah_Arendt` (œuvre « Pensée sans rideau » inexistante) et `John_Stuart_Mill` (attributions fausses, coquilles) ; `Charles_Baudelaire` (citation mal référencée) ; `Buber` (« Tout la vie réelle… »).

### 10.1 Lots — un lot = un commit, dans cet ordre

| Lot | Contenu | Cible | Critère de sortie |
|---|---|---|---|
| **L1 — hubs critiques** | `C_Philosophes/John_Stuart_Mill.md` (45 l., cité 19×) et `Hannah_Arendt.md` (49 l., cité 14×) : corriger les erreurs factuelles, compléter bio/œuvres/idées/relations, citations sourcées | ≥ 85 l. chacun | verify vert ; les deux fiches n'ont plus d'œuvre ni d'attribution fantôme |
| **L2 — A2.a** | `D_Oeuvres/Meditations_Descartes` (58), `Essai_connaissance_Hume` (50) | 70-78 l. | template respecté, 3 citations vérifiées, retour `**Œuvre**` présent chez les auteurs |
| **L3 — A2.b** | `Organon_Aristote` (51), `Genealogie_Morale_Nietzsche` (49) | 65-72 l. | idem |
| **L4 — A2.c** | `Modernite_liquide_Bauman` (50), `Simulacres_Simulation_Baudrillard` (51), `Le_Differend_Lyotard` (64) | 65-72 l. | idem |
| **L5 — A3.a concepts** | `Liberte` (27), `Verite` (29), `Connaissance` (27), `Etre` (26), `Justice` (27), `Raison` (28) | ≥ 45 l. chacun | sections « problème / distinctions / figures / débats / voir aussi », citations vérifiées |
| **L6 — A3.b concepts** | `Dialectique` (28), `Bien` (27), `Methode` (26), `Progres` (25), `Histoire` (32), `Eudaimonia` (26) | ≥ 45 l. chacun | idem |
| **L7 — A4.b penseurs** | `Charles_Baudelaire` (56), `Buber` (69), `Kierkegaard` (45) | 70-85 l. | erreurs corrigées, citations exactes |
| **L8 — finition A1 + docs** | coquilles des 4 fiches A1 ; `PLAN.md` §0/§9 ; `TODO.md` ; `GOAL.md` ; checklist publique `README.md` (A7) | — | `depth_metrics --zone work` ≤ 5 items sous 70 ; doc à jour |

### 10.2 Règles de vérification (non négociables)

1. **Aucune citation inventée.** Toute citation ajoutée est vérifiée contre Wikisource / Perseus / SEP / IEP (≥ 2 sources quand c'est un fait contesté) ; une paraphrase est étiquetée « paraphrase ».
2. **Ficher d'abord, lier ensuite** : vérifier chaque cible par `ls` avant d'écrire un lien.
3. **Retours dans le même commit** : `verify_links.py --bidirectional <dossier>` vert sur les zones touchées avant `git add`.
4. **Un lot = un commit**, message `L<n> — <résumé> (<n> fiches, <lignes>)`.
5. **Profondeur honnête** : la cible est le niveau d'explication (arguments, limites, postérité), pas le remplissage.
6. **Pas de batch de subagents** sans accord explicite (§6).

### 10.3 Définition de « session réussie »

- L1→L8 commités (ou arrêt explicite documenté), `verify_links.py` vert, 0 cassé, bidirectionnalité à z dette hors `Shankara→Plotin`.
- Plus aucune erreur factuelle connue sur les fiches touchées ; les 2 hubs majeurs (Mill, Arendt) ≥ 85 l.
- `PLAN.md` §0, `TODO.md` et `GOAL.md` reflètent l'état réel du disque.

### 10.4 Bilan de la session (2026-10-18)

**Tous les lots sont commités.** Commits : `6723a04` (plan), `15a1773` (L1), `b8b3159` (L2), `9dc151f` (L3), `f6bcd8a` (L4), `64bf700` (L5), `8fe4eef` (L6), `c945871` (L7), L8 (ce commit).

| Lot | Résultat | Avant → après |
|---|---|---|
| **L1** | Mill 87 l. · Arendt 86 l. — erreurs factuelles corrigées (œuvre fantôme d'Arendt, attributions de Mill), citations vérifiées, retours Said/Mbembe/Nussbaum + Travail/Justice/Logique | 45 → 87 · 49 → 86 |
| **L2** | Méditations 70 l. (structure et citations corrigées) · Enquête Hume 76 l. (confusion Locke/Hume levée) | 58 → 70 · 50 → 76 |
| **L3** | Organon 67 l. (dix catégories, six traités) · Généalogie 65 l. (citation étrangère retirée, IIIe dissertation corrigée) | 51 → 67 · 49 → 65 |
| **L4** | Modernité liquide 65 l. (citations inventées retirées, *Liquid Surveillance* 2013) · Simulacres 70 l. (Borges corrigé, épigraphe exacte) · Différend 71 l. (réception) | 50 → 65 · 51 → 70 · 64 → 71 |
| **L5** | Liberté 48 · Vérité 49 · Connaissance 46 · Être 45 · Justice 49 · Raison 48 | 25-32 → 45-49 |
| **L6** | Dialectique 45 · Bien 45 · Méthode 47 · Progrès 46 · Histoire 45 · Eudaimonia 46 — sections « à compléter » soldées | 25-32 → 45-47 |
| **L7** | Baudelaire 81 l. (dates, citations, réception) · Buber 80 l. · doublon Kierkegaard fusionné (90 l.) | 56 → 81 · 69 → 80 |
| **L8** | Quatre piliers A1 réécrits : République 85 · Kant 85 · Spinoza 82 · Heidegger 82 | 72-78 → 82-85 |

**Métriques finales** (`depth_metrics.py`) : **89 items sous seuil** (contre 113) — penseurs **9** (contre 14), œuvres **5** (contre 12), concepts **75** (contre 87). `verify_links.py` : **331 fichiers, 4112 liens, 0 cassé, 0 fuite** ; bidirectionnalité à **z dette** hors `Shankara→Plotin`.

**Reste ouvert, par rendement** : les 5 œuvres < 70 l. (`Matiere_et_memoire_Bergson` 65, `Cybernetics_Wiener` 65, `La_Condition_postmoderne_Lyotard` 53, `Empire_Hardt_et_Negri` 61, `Structure_Revolutions_Kuhn` 50) ; les 9 penseurs < 50 l. (Moreas, Poe, Jung, Lacan, Proust, Lefebvre, Newton, Stiegler, Laplace) ; les ~75 concepts sous seuil (les plus cités d'abord : Anthropocene, Differend, Causalite, Determinisme, Ethique, Libre_arbitre, Neant).

---

## 11. RELANCE — lots M1→M4 (2026-10-18, après L1→L8)

**Constat :** 89 items sous seuil — 5 œuvres, 9 penseurs, 75 concepts. Les hubs majeurs et les concepts
noyaux sont faits ; il reste les items à petit gap (gain rapide) et les concepts très cités encore courts.

| Lot | Contenu | Cible |
|---|---|---|
| **M1 — œuvres** | `Matiere_et_memoire_Bergson` (65), `Cybernetics_Wiener` (65), `La_Condition_postmoderne_Lyotard` (53), `Empire_Hardt_et_Negri` (61), `Structure_Revolutions_Kuhn` (50) | 70 l. (Kuhn 55) |
| **M2 — penseurs** | `Jean_Moreas` (45), `Edgar_Allan_Poe` (44), `Jung` (48), `Lacan` (44), `Proust` (44), `Henri_Lefebvre` (43), `Isaac_Newton` (43), `Stiegler` (43), `Laplace` (42) | ≥ 50 l. |
| **M3 — concepts à petit gap** | 14 concepts à ≤ 6 lignes du seuil (Inconscient, Milieu_associe, Intuition, Duree, Idealisme_subjectif, Das_absolute_Ich, Satisfaction_vicaire, Neant, Tabula_Rasa, Raison_dEtat, Intersectionnalite, Epoche, Hyperobjet, Tathandlung) | seuil (30 ou 45) |
| **M4 — concepts très cités** | `Alienation` (25/45), `Langage` (27/45), `Substance_ousia` (24/45), `Teleologie` (26/45), `Souverainete` (26/45), `Authenticite` (25/45) | ≥ 45 l. |

Mêmes règles qu'au §10 : un lot = un commit, citations vérifiées, `verify_links.py` vert, z dette.
Priorité de correction : toute fuite d'anglais/chinois et toute citation inventée rencontrée en route.

### 11.1 Bilan de la relance M1→M4 (2026-10-18)

**Tous les lots commités** : `6226615` (M1), `9074c05` (M2), `92f6781` (M3), `716dafe` (M4).

| Lot | Résultat |
|---|---|
| **M1 — œuvres** | Bergson 71 · Wiener 71 · Condition postmoderne 70 · Empire 70 · Kuhn 56 — **0 œuvre sous seuil**. Corrections : fuite de chinois dans *Empire*, citation inventée de Kuhn, citations de Lyotard re-sourcées, dates de Stiegler/Lefebvre/Moréas |
| **M2 — penseurs** | Moréas 65 · Poe 70 · Jung 66 · Lacan 69 · Proust 70 · Lefebvre 67 · Newton 67 · Stiegler 68 · Laplace 66 — **0 penseur sous seuil**. Dates et œuvres corrigées (Moréas 1856-1910, Lefebvre Hagetmau/Pau, Stiegler 1952-2020, Newton *Principia*, Poe *Tamerlane*, Lacan *Écrits*) |
| **M3 — concepts petit gap** | 14 concepts complétés (Inconscient, Milieu associé, Intuition, Durée, Idéalisme subjectif, Das absolute Ich, Satisfaction vicaire, Néant, Tabula rasa, Raison d'État, Intersectionnalité, Épochè, Hyperobjet, Tathandlung) |
| **M4 — concepts très cités** | Aliénation 46 · Langage 45 · Substance/ousia 47 · Téléologie 45 · Souveraineté 45 · Authenticité 45 |

**Métriques finales** : **55 items sous seuil** (contre 89 au début de la relance) — **0 penseur**, **0 œuvre**, 55 concepts. `verify_links.py` : 331 fichiers, 4162 liens, 0 cassé, 0 fuite ; bidirectionnalité à z dette hors `Shankara→Plotin`.

**Reste ouvert** : 55 concepts (les plus cités : `Moteur_immobile` 20/45, `Maieutique` 21/45, `Intellectualisme_moral` 20/45, `Examen_de_vie` 20/45, `Question_socratique` 20/45, `Socratisme` 20/45, `Conscience` 39/45, `Temps` 35/45). Puis A5/A6/A7.

---

## 12. SESSION N1→N3 — « Angoisse existentielle » (2026-10-19)

**Départ :** le concept `E_Concepts/Angoissee/Angoissee.md` (26 l.) portait deux choses distinctes — la
**catégorie** technique (le vertige de la liberté kierkegaardien, la rencontre du néant heideggérienne, la
conscience de sa propre possibilité sartrienne) et une **grille appliquée** (quel trouble existentiel
concret, quel philosophe, quelle réponse). La grille était noyée dans la catégorie, et trois des huit
philosophes de la grille (Épictète, Sénèque, Marc Aurèle) n'avaient **aucune fiche**.

**Décision (Jean-Christophe, 2026-10-19) :** *séparer*. `Angoissee` est conservé tel quel pour la catégorie ;
`Angoisse_existentielle` prend la grille. Ficher d'abord, lier ensuite : les fiches manquantes sont créées
avant d'être liées.

| Lot | Contenu | Cible | Résultat |
|---|---|---|---|
| **N1** | `E_Concepts/Angoisse_existentielle/Angoisse_existentielle.md` + 8 réciproques (Épicure, Camus, Schopenhauer, Kierkegaard, Sartre, Pascal, Montaigne, Arendt) | ≥ 45 l. | **102 l.** · 8 entrées, tableau 8 lignes, « Limites de la grille », « Postérité » |
| **N2** | `C_Philosophes/Epictete` · `Seneque` · `Marc_Aurele` + `D_Oeuvres/{Manuel_d_Epictete, Entretains_Epictete, Lettres_a_Lucilius_Seneque, Pensees_Marc_Aurele}` | ≥ 50 l. (penseurs) · 70 l. (œuvres) | **85 · 93 · 87 l.** (penseurs) · **70 · 70 · 70 · 73 l.** (œuvres) |
| **N3** | `PLAN.md` · `TODO.md` · `GOAL.md` | — | ce commit |

### 12.1 Citations — sources vérifiées, aucune invention

| Auteur | Passage | Source |
|---|---|---|
| Épictète | *Manuel* ch. 1, 3, 5 | éd. **Schenkl** (1916) — Wikisource / epictetus-enchiridion.org |
| Épictète | *Les Entretiens* I.1 | trad. **V. Courdaveaux**, Didier, 1862 — Wikisource |
| Sénèque | *Lettres à Lucilius* I | trad. **J. Baillard**, Hachette, 1914 — Wikisource |
| Sénèque | *De la colère* II.10 · *Lettres* 103 | citées en note de la trad. **Barthélemy-Saint-Hilaire** des *Pensées* (Wikisource) |
| Marc Aurèle | *Pensées* II.1, II.4, II.6, II.13, II.14, II.16, II.17 | trad. **J. Barthélemy-Saint-Hilaire**, Germer-Baillière, 1876 — Wikisource |
| Schopenhauer | *Le Monde comme volonté et comme représentation* I § 16 | trad. **A. Burdeau**, Alcan, 1912 — Wikisource |
| Kierkegaard | « Rotation des récoltes » (*L'Alternative*, 1843) | **paraphrase signalée** — pas de texte français disponible |
| Schopenhauer | *L'Art d'avoir toujours raison* (1830) | **paraphrase signalée** |
| Sartre | solitude, oisivité, ennui | **paraphrase signalée** |

### 12.2 Bilan

- **Métriques** : `verify_links.py` — **339 fichiers, 4330 liens, 0 cassé, 0 fuite `wiki/`** ; bidirectionnalité
  à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **0 penseur, 0 œuvre sous seuil**, 55 concepts
  (55 avant la session : le nouveau concept est au-dessus du seuil, les 55 restants sont des concepts anciens).
- **Dette soldée** : les trois stoïciens qui manquaient au corpus ont désormais une fiche ; les quatre œuvres
  stoïciennes canoniques aussi.
- **Reste ouvert** : 55 concepts sous seuil (les plus cités : `Moteur_immobile` 20/45, `Maieutique` 21/45,
  `Intellectualisme_moral` 20/45, `Examen_de_vie` 20/45, `Question_socratique` 20/45, `Socratisme` 20/45,
  `Conscience` 39/45, `Temps` 35/45) ; puis A5/A6/A7.

## 13. SESSION P1→P8 — concepts sous seuil, par lots (2026-10-20)

**Départ :** la session N1→N3 laissait **55 concepts sous le seuil** (45 l. si cités ≥ 8 fois, 30 l.
sinon). L'ordre de PLAN §11.1 s'applique — les plus cités d'abord : `Moteur_immobile` 20/45,
`Maieutique` 21/45, `Intellectualisme_moral` 20/45, `Examen_de_vie` 20/45.

**Règles de la série :** un lot = un commit · trois fiches par lot · aucune création de fiche ni
d'œuvre, seulement de la profondeur là où le graphe cite déjà · toute citation reprise du corpus
(donc déjà vérifiée) ou signalée comme paraphrase · toute réciproque posée dans le **même** commit ·
`verify_links.py --bidirectional` vert avant chaque commit.

| Lot | Fiches | Avant → après | Point du travail |
|---|---|---|---|
| **P1** | `Angoissee` | 26 → **75** | la catégorie jumelle de la grille N1 : le mot et ses voisins (*Furcht* / *Angst* / *Unruhe*), les trois figures, les trois dérives, les limites |
| **P2** | `Conscience` · `Temps` | 39 → **66** · 35 → **57** | les deux sens de « conscience » et l'intersubjectivité ; la temporalité comme projet ; l'instant kierkegaardien |
| **P3** | `Mort` · `Examen_de_vie` | 20 → **55** · 20 → **56** | la mort comme limite et comme apportion ; l'examen socratique et stoïcien |
| **P4** | `Beaute_Esthetique` · `Dignite_Homme` · `Scepticisme` | 28 → **54** · 25 → **53** · 25 → **67** | le jugement de goût ; les trois formulations de la dignité ; les tropes de Sextus |
| **P5** | `Observation` · `Realisme_des_universaux` · `Augustinisme` | 26 → **51** · 26 → **56** · 26 → **55** | les trois régimes d'observation ; les trois questions sur l'universal ; le noyau doctrinal augustinien |
| **P6** | `Argument_ontologique` · `Post-verite` · *Critique de la faculté de juger* (œuvre) | 25 → **56** · 23 → **48** · 58 → **71** | la structure de l'argument et sa critique kantienne ; la post-vérité ; l'œuvre repassait sous son seuil |
| **P7** | `Maieutique` · `Utopie` · `Metarecit` | 21 → **56** · 25 → **55** · 25 → **47** | l'*elenchos* en cinq moments ; la forme dialoguée de l'utopie ; le différend contre le métarécit |
| **P8** | `Tolerance` · `Intellectualisme_moral` · `Fides_quaerens_intellectum` | 25 → **59** · 20 → **47** · 26 → **63** | ce que la tolérance n'est pas ; l'objection d'Aristote à Socrate ; *credo ut intelligam* |

### 13.1 Effets de bord corrigés au passage

- `D_Oeuvres/Critique_Jugement_Kant` repassait sous le seuil de 70 l. : une œuvre citée ≥ 3 fois relève du
  seuil de 70, et non de 55 — le lien ajouté en P4 depuis `Beaute_Esthetique` l'avait fait basculer.
- Trois Anglicismes de cette œuvre corrigés au passage : « pleasure », « however », « l'respect ».
- Liens cassés détectés en cours de route et corrigés : `E_Concepts/Bien` (nom de fichier manquant),
  `E_Concepts/Liberte_arbitre` → `E_Concepts/Libre_arbitre/Libre_arbitre`, `E_Concepts/Fides_quaerens_intellectum`
  (nom de fichier manquant), `E_Concepts/Epoque/Epoque` → `E_Concepts/Epoche/Epoque` ; auto-lien supprimé dans
  `Beaute_Esthetique` et `Argument_ontologique`.

### 13.2 Bilan

- **Métriques** : `verify_links.py --bidirectional` — **339 fichiers, 4530 liens, 0 cassé, 0 fuite `wiki/`** ;
  bidirectionnalité à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **0 penseur, 0 œuvre sous
  seuil**, **37 concepts** (55 avant la série : **18 concepts sortis du seuil**).
- **Dette soldée** : 18 concepts remis au niveau de profondeur, 1 œuvre complétée, 1 bascule de seuil
  détectée et réparée.
- **Reste ouvert** : **37 concepts** sous seuil — les plus cités : `Theorie_des_Formes` 28/45,
  `Ignorance_socratique` 20/45, `Moteur_immobile` 20/45, `Scolastique` 27/45, `Intentionnalite` 26/45,
  `Nominalisme` 26/45, `Idee_innee` 25/45, `Obedissance_a_la_conscience` 20/45, `Les_quatre_causes` 26/45,
  `Juste_milieu` 24/45, `Causalite` 20/45, `Symbole` 18/45, `Zoon_politikon` 23/45, `Inconscient` 32/45 —
  puis 23 concepts à 30 l. (`Anthropocene`, `Differend`, `Simulacre`, `Determinisme`, `Ethique`, `Forme`…).

## 14. SORTIE DU COFFRE — `wiki/` (export Karpathy) retiré du suivi git (2026-10-20)

**Constat.** `wiki/` (49 pages, 264 Ko) est l'artefact d'un outil LLM externe (« Karpathy LLM
Wiki ») : il ingère une fiche `C_Philosophes/` et produit une relecture « wiki » (entités / concepts /
sources, front-matter `type:` `sources:` `aliases:`). Historique lu dans `wiki/liaison_plan.md`
(deplacé vers `notes/liaison_plan_karpathy_wiki.md`) et `wiki/log.md` :

- **07→09 sept. 2026** — quatre ingérations (Fichte, Socrate, Anselme, Aristote) → 49 pages générées.
- **11 sept. 2026** (`3501cfc`) — option (a) « Convertir » retenue : les ~27 concepts du wiki deviennent
  des fiches `E_Concepts/` (25 créées) avec 35 retours dans les fiches penseurs. **Les quatre familles
  (A-D) sont traitées** : le rôle de donneur de graphe est épuisé.
- **Depuis, plus aucun commit ne touche `wiki/`** : l'export est figé au 09-09, six semaines de retard
  sur le coffre, et son pipeline LLM n'est plus configuré (`llm_config_status: failed`).

**Décision.** Retirer `wiki/` du suivi git, le conserver en local.

- `git mv wiki/liaison_plan.md notes/liaison_plan_karpathy_wiki.md` — c'est un **document de projet**, pas
  un artefact d'outil : il reste versionné, à côté des autres `notes/`.
- `git rm -r --cached wiki/` + `wiki/` au `.gitignore` — les 49 pages quittent l'index, **le dossier reste
  sur le disque**, et l'outil peut le régénérer.
- Rien n'est perdu : l'historique git conserve tout (`3501cfc` et suivants).

**Pourquoi.** Tout l'outillage du dépôt exclut déjà `wiki/` du périmètre (`verify_links.py` : « fuites
`wiki/` » ; `unify_links_root.py` : « wiki/ = format propre ») : les 49 pages ne sont jamais vérifiées
et ne comptent pas dans les 4530 liens. Un duplicata généré et périmé, avec une convention de noms
différente (accents, slugs) et un front-matter propriétaire, n'a pas sa place dans le coffre Obsidian,
dont l'unicité de source de vérité est la règle.

**Portée.** Aucun fichier du coffre n'est modifié ; `verify_links.py` et `depth_metrics.py` sont
inchangés (339 fichiers, 4530 liens, 0 cassé, 0 fuite).

## 15. SESSION P9→P21 — la file des concepts sous seuil est vidée (2026-10-20)

**Départ :** la série P1→P8 (§13) avait ramené la file de 55 à 37 concepts sous le seuil. Les 37
restants — de `Theorie_des_Formes` (17 citations, 28 l.) à `Correspondance` (1 citation, 13 l.) —
ont été traités par lots successifs, du plus cité au moins cité, sur le même modèle qu'en P1→P8 :
un lot = un commit, aucune fiche créée, toute citation reprise du corpus ou signalée comme
paraphrase, toute réciproque posée dans le même commit.

| Lot | Fiches | Résultat |
|---|---|---|
| **P9** | `Theorie_des_Formes` · `Ignorance_socratique` · `Moteur_immobile` | **81** · **60** · **60 l.** — les trois objections du *Parménide*, la formule socratique et ses trois sens, les trois attributs du premier moteur |
| **P10** | `Scolastique` · `Intentionnalite` · `Nominalisme` | **61** · **65** · **64 l.** — la *quaestio* et ses quatre temps, le couple noèse/noème, l'argument occasionnel d'Ockham |
| **P11** | `Idee_innee` · `Obedissance_a_la_conscience` · `Les_quatre_causes` | **70** · **59** · **73 l.** — les trois versions de Descartes, l'épisode du *Criton*, les quatre questions d'Aristote |
| **P12** | `Anthropocene` · `Differend` · `Simulacre` | **49** · **37** · **52 l.** — le débat de datation, les genres de phrases, les quatre stades de l'image |
| **P13** | `Heteronormativite` · `Performativite` · `Modernite_liquide` | **38** · **41** · **37 l.** — la norme et non la nature, l'acte de langage performatif, les tests de la métaphore |
| **P14** | `Juste_milieu` · `Causalite` · `Symbole` | **63** · **68** · **64 l.** — le milieu « relatif à nous », les quatre questions de la causalité, la triade de Peirce |
| **P15** | `Communs` · `Idee` · `Matiere` | **48** · **34** · **38 l.** — bien public et bien commun, les quatre sens de l'Idée, le couple hylè/morphè |
| **P16** | `Simulacre` · `Anthropocene` · `Communs` | **52** · **49** · **48 l.** — ces trois concepts, cited ≥ 8 fois, repassaient sous le seuil de 45 l. : complétion en conséquence |
| **P17** | `Determinisme` · `Ethique` · `Memoire` | **35** · **36** · **36 l.** — le problème de la liberté, les trois questions de l'éthique, la mémoire comme orientation du temps |
| **P18** | `Espace` · `Refoulement` · `Savoir` | **37** · **36** · **44 l.** — les trois traditions de l'espace, les trois questions du refoulement, savoir et pouvoir |
| **P19** | `Mystere` · `Musique` · `Correspondance` | **33** · **36** · **30 l.** — les quatre sens du mystère, la musique comme cas philosophique, le système des correspondances |
| **P20** | `Zoon_politikon` · `Question_socratique` · `Socratisme` | **47** · **45** · **46 l.** — politès et logos, les trois formes de la question socratique, les petits socratiques |
| **P21** | `Inconscient` · `Forme` · `Libre_arbitre` · `Responsabilite` | **55** · **47** · **47** · **47 l.** — inconscient freudien et jungien, les quatre emplois de la forme, la compatibilité, les quatre formes de responsabilité |

### 15.1 Ce que la série a révélé

- **Le seuil est à deux vitesses** : 45 l. pour un concept cité ≥ 8 fois, 30 l. sinon. Ajouter un lien
  peut donc **faire remonter** une fiche de la catégorie basse à la catégorie haute : c'est arrivé à
  `Simulacre`, `Anthropocene` et `Communs` en P16, qui ont dû être complétés une seconde fois.
- **Les liens cassés se cachent dans les ajouts** : dix-sept ont été introduits puis corrigés dans
  la même série (noms de fichiers manquants comme `E_Concepts/Bien` ou `E_Concepts/Nature`,
  cibles inexistantes comme `C_Philosophes/Elinor_Ostrom`, auto-liens).
- **Les fiches sans contrepartie** : `Michael Warner`, `J. L. Austin`, `Elinor Ostrom` et `Hans Jonas`
  n'ont pas de fiche dans le corpus ; ils sont désormais laissés en prose plutôt que liés vers
  des fichiers absents.

### 15.2 Bilan

- **Métriques** : `verify_links.py --bidirectional` — **339 fichiers, 4675 liens, 0 cassé, 0 fuite `wiki/`** ;
  bidirectionnalité à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **TOTAL sous
  seuil : 0** : plus aucun penseur, aucune œuvre, aucun concept sous le seuil de profondeur.
- **Dette soldée** : la dette de profondeur du dépôt est **entièrement soldée** — 55 concepts sous
  seuil au début de la série P, 0 aujourd'hui.
- **Reste ouvert** : les seuils de profondeur ne sont plus une dette ; les pistes qui restent sont
  désormais **qualitatives** (A5 : liens concept→enseignement ; A6 : publication ; A7 : checklist
  de validation publique) et une relecture croisée des fiches de courant.

## 16. SESSION Q1→Q4 — la structure du coffre (2026-10-20)

**Départ :** la série P1→P21 avait soldé la dette de profondeur (`depth_metrics.py` : 0 sous
seuil), mais l 'analyse de graphe montrait que le coffre avait une **autre** dette, structurelle :
la couche « œuvres » et l 'index étaient squelettiques.

| Mesure (2026-10-20) | Avant Q | Après Q |
|---|---|---|
| Fiches d 'œuvres | 30 | **37** |
| Concepts reliés à au moins une œuvre | 20 / 99 (20 %) | **71 / 99 (72 %)** |
| Penseurs sans lien entrant depuis une page de période | 19 | **2** (Dōgen et Watsuji, désormais dans leur tradition) |
| Penseurs à ≤ 2 liens entrants | 16 | **9** (dont 5 figures de tradition à faible densité) |
| Œuvres canoniques à ≤ 2 liens entrants | 11 | **0** |
| Fiches de penseur (toutes traditions) | 138 | **152** (136 + 16) |
| Liens / fichiers (périmètre du coffre) | 4 675 liens / 339 fichiers | **4 933 liens / 349 fichiers** |

### 16.1 Les quatre lots

| Lot | Objet | Contenu |
|---|---|---|
| **Q1** | Couche œuvres — création | 7 fiches d 'œuvres pour les textes les plus cités du corpus : `Metaphysique_Aristote` (80 l.), `Apologie_Socrate` (78 l.), `Essais_Montaigne` (76 l.), `Cinquieme_Meditation_Descartes` (73 l.), `Criton_Platon` (71 l.), `Encyclopedie_Diderot` (71 l.), `De_Anima_Aristote` (70 l.) — plus le maillage : 7 tableaux « Œuvres majeures » convertis en liens, 5 lignes ajoutées (Socrate, Thomas d 'Aquin, Descartes), 30 liens concept → œuvre, 3 réciproques |
| **Q2** | Couche œuvres — maillage | Les 11 œuvres canoniques à ≤ 2 liens sont ancrées par les fiches qui les citent (30 liens, chacun justifié par une mention réelle dans la fiche cible) ; 4 mentions justifiées ajoutées là où l 'auteur était absent (Beauvoir, Simondon, Debord) ; rééquilibrage de profondeur de 3 œuvres et de la Matière |
| **Q3** | Index | 19 penseurs invisibles → 2 : figures inscrites dans les pages de période (Xénophon, Bruni, Budé, La Ramée, Pomponazzi, Newton, Poe, Lacan, Freud, Jung, Kuhn, Proust, Laplace, Debord, Stiegler, Lefebvre), 3 lignes de tableau complétées, 14 liens d 'ancrage concept → penseur, les 2 micro-dettes soldées (Mystere → Plotin, Libre arbitre → Pomponazzi), 13 réciproques |
| **Q4** | Traditions | 3 fiches créées (Philon d 'Alexandrie, Maïmonide, Ibn Khaldoun) ; Dōgen et Watsuji déplacés vers `A_Grege_Traditions/Japonaise/` (5 liens entrants corrigés) ; pages Hébraïque, Islamique et Japonaise mises à jour ; 10 réciproques |

### 16.2 Ce que la série a appris

- **Le seuil de profondeur est un movable, pas un plancher** : ajouter des liens fait remonter
  la catégorie d 'une fiche (45 l. au-delà de 8 citations, 30 l. en deçà). Six fiches ont dû
  être complétées une seconde fois (Simulacre, Anthropocène, Communs, Matière, De l 'âme,
  Organon, Éthique à Nicomède, Généalogie de la morale, Structure des révolutions
  scientifiques, Modernité liquide).
- **L 'index était un trou plus grave que la profondeur** : une page de période est la porte
  d 'entrée du coffre, et 19 penseurs y étaient invisibles.
- **Les traditions sont une question de classement autant que de contenu** : Dōgen et Watsuji
  étaient des « philosophes occidentaux » du point de vue du dossier. Leur déplacement, avec
  correction de tous les liens entrants, a rendu la page japonaise cohérente.
- **La vérification des liens a un coût réel** : chaque lot a produit des liens cassés
  (noms de fichiers inexistants, cibles absentes) et des réciproques manquantes — d 'où le
  contrôle systématique avant chaque commit.

### 16.3 Reste ouvert

- **116 fiches de penseur sur 152 n 'ont toujours aucune œuvre liée** : c 'est la limite
  structurelle d 'un corpus de 37 œuvres pour 152 penseurs. Le rattrapage suppose des
  fiches d 'œuvres, pas du maillage — c 'est le chantier suivant, s 'il y en a un.
- 5 figures de tradition (Confucius, Han Feizi, Mahavira, Nezahualcoyotl, Mogobe Ramose)
  restent à ≤ 2 liens entrants : elles gagneraient à être liées à leur page de tradition et
  à un concept.
- L 'asymétrie `Shankara→Plotin` reste la seule réciproque manquante — voulue.

## 17. SESSION R1→R7 — l'ossature : couche œuvres, index, validation (2026-10-20)

**Départ :** après Q1→Q4, le coffre est sain (349 fichiers, 4 933 liens, 0 cassé, 0 sous
seuil de profondeur) mais l 'analyse de graphe montre que la dette restante n 'est plus de
profondeur, elle est **structurelle** : la couche des œuvres est squelettique et le coffre
n 'a pas de table des matières.

| Mesure (2026-10-20) | Avant R | Objectif |
|---|---|---|
| Fiches d 'œuvres | 37 | **~61** (R2 : +12, R3 : +12) |
| Fiches de penseur avec ≥ 1 œuvre liée | 36 / 159 (23 %) | **≥ 47 / 159** |
| Concepts reliés à une œuvre | 71 / 99 (72 %) | **99 / 99** (R4) |
| Penseurs invisibles (index) | 6 | **2** (R5) |
| Orphelins (0 lien entrant) | 1 | **0** (R5) |
| Table des matières | absente | **`INDEX.md`** (R6) |
| Métriques reproductibles | non (scripts `/tmp`) | **3 scripts du dépôt** (R1) |

### 17.1 Les lots

| Lot | Objet | Contenu | Critère de fin |
|---|---|---|---|
| **R1** | L'instrument | `scripts/coverage_report.py`, `scripts/citation_check.py`, `scripts/artifact_check.py` — les mesures deviennent reproductibles et les défauts reproductibles | 3 scripts verts, documentés ; les défauts qu'ils révèlent sont corrigés dans le même lot |
| **R2** | Œuvres, tranche 1 | 12 fiches — **un ouvrage central par penseur**, penseurs classés par nombre de liens entrants : Hegel, Rousseau, Foucault, Comte, Kierkegaard, Levinas, Mill, Butler, Pascal, Hobbes, Husserl, Locke | +12 fiches ≥ 70 l., chacune à ≥ 3 liens entrants ; « penseurs sans œuvre liée » 111 → 98 |
| **R3** | Œuvres, tranche 2 | 13 fiches — même méthode, rangs 13 à 25 : Habermas, Leibniz, Wittgenstein, Schopenhauer, Épicure, Pétrarque, Machiavel, Voltaire, Thomas More, Érasme, Rawls, Latour, Morton | « penseurs sans œuvre liée » 98 → **92** (objectif ≤ 104 ✅) |
| **R4** | Les 28 concepts sans œuvre | Créer les œuvres qu'ils invoquent (Butler, Latour, Heidegger, Nietzsche…) et lier chaque concept | couverture concept→œuvre : 72 % → **100 %** |
| **R5** | Concepts manquants, traditions faibles | `E_Concepts/Alterite` (Levinas), `E_Concepts/Teotl` (Mesoamérique) ; ancrage des 5 figures de tradition faibles | 0 orphelin ; 0 invisible hors les figures japonaises |
| **R6** | La table des matières | `INDEX.md` — 7 périodes, 8 traditions, 10 disciplines, fiches de penseur, œuvres, concepts ; le README cesse d'être le seul point d'entrée | chaque racine accessible en un clic |
| **R7** | Validation avant publication | Audit de citation sur toutes les fiches (74 avertissements : citations en prose à attribuer) ; checklist A7 | 0 erreur, 0 avertissement, aucun artefact |

### 17.2 Ce que R1 a déjà|Appris

- **Un instrument manque à un dépôt** : les trois scripts sont écrits en quatre minutes de
  lecture, et le premier passage de `artifact_check.py` a trouvé **11 défauts dans les
  fiches créées en Q1** (fragments CJK, jointures `mot.mot`, gras jamais refermé) que le
  contrôle ad hoc de la session n'avait pas vus. L'instrument remplace la vigilance.
- **La détection des mots anglais n'est pas fiable** : elle produit 500 faux positifs
  (titres d'œuvres, citations en anglais, références académiques). Elle a été remplacée par
  la détection des **tics de génération** (`hmm`, `lorem`, `???`), qui ne produit aucun
  faux positif.
- **Les seuils de citation** : un bloc de citations est cohérent si l 'attribution est dans
  le bloc, pas nécessairement sur la première ligne — le contrôle compare le bloc entier.

### 17.3 Garde-fous

Un lot = un commit · `verify_links.py --bidirectional` vert · `depth_metrics.py` à 0 ·
`citation_check.py` et `artifact_check.py` à 0 erreur avant chaque commit · aucune citation
inventée · paraphrases étiquetées · « ficher d'abord, lier ensuite » · pas de batch de
subagents sans accord explicite · l 'asymétrie voulue `Shankara→Plotin` n 'est jamais cassée.

### 17.3 Bilan de la série R (2026-10-20) — mesuré sur disque

| Mesure | Avant R | Objectif annoncé | **Résultat** |
|---|---|---|---|
| Fiches d 'œuvres | 37 | ~61 | **75** |
| Fiches de penseur avec ≥ 1 œuvre liée | 36 / 159 | ≥ 47 / 159 | **68 / 159 (43 %)** |
| Concepts reliés à une œuvre | 71 / 99 | 99 / 99 | **101 / 101 (100 %)** |
| Penseurs invisibles (index) | 6 | 2 | **0** |
| Orphelins (0 lien entrant) | 1 | 0 | **0** |
| Forces faibles (≤ 2 liens entrants) | 9 | 0 | **0** |
| Table des matières | absente | `INDEX.md` | **656 lignes, générées** |
| Métriques reproductibles | scripts ad hoc dans `/tmp` | 3 scripts du dépôt | **5 scripts** (+ `build_index.py`) |
| Audit de citation | 74 avertissements | 0 | **0 erreur, 0 avertissement** |
| Artefacts de génération | 11 dans les fiches Q1 | 0 | **0** |
| Liens | 4 933 | — | **6 009** (390 fichiers) |

**Ce que la série a appris (au-delà du programme) :**

- **La dette n 'était pas où on la voyait.** La profondeur était déjà soldée (série P) : ce
  qui restait était un **déficit de couche** — 37 œuvres pour 159 penseurs, et 28 concepts
  qui citaient un livre sans que le livre ait de fiche. Créer l 'œuvre *et* la rattacher
  au concept, dans le même lot, est ce qui a porté la couverture de 72 % à 100 %.
- **Un index change la métrique, pas le coffre.** L 'index a fait monter de 479 le nombre
  de liens entrants, et donc les seuils de profondeur de 11 fiches. La correction a été
  faite dans l 'outillage, pas dans les fiches : un catalogue n 'est pas une référence de
  fond (`depth_metrics.py` et `coverage_report.py` excluent désormais la documentation
  racine). C 'est le contre-exemple type du *Goodhart* appliqué à un dépôt de fiches.
- **Le critère de choix a changé en cours de route, et il fallait l 'écrire.** R2 et R3
  étaient planifiés sur les « titres les plus annoncés » — c 'est-à-dire sur le décompte
  brut des titres cités dans les tableaux « Œuvres majeures ». Ce décompte hissait six
  opuscules de Pétrarque (*Canzoniere*, *Trionfi*, *De remediis*, *De viris illustribus*,
  *De vita solitaria*, *De otio religioso*) et écartait des penseurs très cités. Le critère
  retenu est finalement **un ouvrage central par penseur, les penseurs étant classés par
  nombre de liens entrants** : chaque fiche sert donc l 'œuvre *et* le penseur qui n 'en
  avait aucune, et la série avance dans l 'ordre de l 'importance réelle. Le tableau des
  lots ci-dessus décrit l 'exécution, pas le plan initial.
- **Un `rmtree` sur un système de fichiers insensible à la casse a supprimé la fiche
  voisine.** En R4, la fiche `Critique_raison_pure_Kant` créée par erreur a été effacée
  avec un `shutil.rmtree` — qui, sous macOS, a pris pour cible la fiche **déjà
  existante** `Critique_Raison_Pure_Kant` (mêmes lettres, casse différente). Elle a été
  restaurée immédiatement par `git checkout --` (85 lignes, intacte) et le doublon a été
  supprimé au bon endroit. Règle qui en découle : **toute suppression d 'un dossier passe
  par `git rm -r`, jamais par un `rmtree` calculé** ; et le nom de dossier doit être relu
  caractère par caractère (`E_Concepts/Epoche`, sans « q », a coûté le même genre
  d 'erreur).
- **Le seuil de citation à 8 est un seuil à deux visages.** Une citation attribuée
  dans une section hors « Citations marquantes » est légitime ; la règle du script
  (`(paraphrase)` obligatoire partout) produisait 74 faux positifs. La règle a été
  reformulée : une citation est valablement attribuée si elle porte une source
  (tiret cadratin, ou parenthèse contenant un nom propre ou un repère de localisation).
- **Le nom de dossier `E_Concepts/Epoche` (sans « q ») a coûté une heure.** Le vérificateur
  le résolvait, mais le lien écrit à la main ne correspondait pas ; sur un système de
  fichiers insensible à la casse, un `rmtree` peut supprimer le fichier voisin. Les
  conventions de nommage sans accents ont donc été re-vérifiées sur les 16 racines.

### 17.4 Ce qui reste ouvert (et pourquoi ce n 'est pas une dette)

**87 penseurs sur 160 n 'ont aucune œuvre liée** (mesure `coverage_report.py` du 2026-10-29 ;
le dénominateur inclut les 7 `F_Auteurs_Contemporains` et les 16 figures des traditions — sur
`C_Philosophes` seul : 64 fiches sur 137). C 'est un **arbitrage de
priorisation**, pas une casse : la série R a traité les 25 penseurs les plus cités, et la
suite naturelle est une série S1→S3 qui traiterait les rangs 26 à 60, dans le même ordre
(classement par nombre de liens entrants), à raison d 'une œuvre centrale par penseur et
par lot de 12 — cible **45 % → ~57 %** (§18.5).

Ce qui reste **fermé** après la série R :

| Dette | État |
|---|---|
| Profondeur des fiches | **soldée** (série P1→P21) — 0 sous le seuil |
| Couverture concept ↔ œuvre | **soldée** (R4) — 101 / 101 |
| Concepts cités sans fiche | **soldés** (R2, R5) — `Altérité`, `Teotl` |
| Figures de tradition isolées | **soldées** (R5) — 0 à ≤ 2 liens entrants |
| Table des matières | **faite** (R6) — `INDEX.md`, générée |
| Reproductibilité des mesures | **faite** (R1, R6) — 5 scripts dans le dépôt |
| Traçabilité des citations | **faite** (R7) — 0 erreur, 0 avertissement |
| Œuvre pour les 87 penseurs restants | **ouvert** — arbitrage, série S1→S3 engagée (§18.5) |

---

## 18. SESSION 2026-10-29 — la dette de fusion, les docs réalignés, le plan de suite

### 18.1 Ce que le disque disait (et que les docs ne disaient plus)

| Mesure | Disque (29-10) | Doc d'avant | Verdict |
|---|---|---|---|
| `verify_links.py` | 402 fichiers · 7 111 liens · 0 cassé · 0 fuite | AGENTS : « 402 / ~7 100 » | ✅ |
| `--bidirectional` | **0 manquante (OK ✓)** | AGENTS : « jamais plus de 39 » | **périmé** — dette soldée par `6932b84` |
| `depth_metrics.py` | 0 penseur / 0 œuvre / 0 concept | PLAN : 0 | ✅ |
| `citation_check.py` | 0 erreur · 0 avertissement | R7 : 0 | ✅ |
| `artifact_check.py` | 0 | — | ✅ |
| Couverture œuvre ↔ penseur | 73/160 (45 %) | AGENTS : 45 % | ✅ |
| Fiches penseurs | **137** | TODO : 143 · PLAN : 138 | **périmé** |
| `INDEX.md` | `--check` → PÉRIMÉ | R6 : généré | **régénéré ce jour** |
| PLAN §0 | annonçait 349 fichiers · 4 933 liens | — | **remesuré** |

Deux périmètres de comptage coexistent : `verify_links.py` (407 fichiers) et
`coverage_report.py` (411). Ne jamais mélanger les deux dans un même énoncé.

### 18.2 La « dette de revue » n'était pas celle des docs

Les 5 fiches annoncées (`Fichte`, `Galilee`, `Feuerbach`, `Taine`, `Machiavel`) portaient
toutes un pied `Fact-check : 2026-09-23`, avec le détail de ce qui avait été vérifié. Ce que
la fusion `5ce4129` avait fait, en revanche : **88 sections réinjectées dans 37 fiches**
(552 lignes), dont 4 `## Notes personnelles` de septembre **contredisant les sections relues**,
et **11 pieds dupliqués**.

| Fiche | Contradiction (section relue ↔ section réinjectée) | Commit |
|---|---|---|
| `Galilee` | `Influences` : « Ficin (l'âme du monde) » ↔ « L'ancienne influence de Ficin est donc retirée » (l.107) ; « inventeur de la science moderne au sens strict » ↔ « cette formule construit un mythe de rupture » | `943bb61` |
| `Machiavel` | « invention… surtout des anti-italiens » ↔ « généralisation inexacte » (l.52) ; pseudo-citation du chap. 18 entre guillemets | `21a2009` |
| `Feuerbach` | contrefactuel « sans Feuerbach, Marx… » ; « retour à Feuerbach » comme devise des *Manuscrits de 1844* (formule non retrouvée) | `2af8e51` |
| `Plotin` | « le philosophe antique le plus influent » ; liens Markdown relatifs, hors du périmètre de `verify_links.py` | `0fbcfe5` |
| 7 fiches | pieds `*Créée le*` en double : Aristote, Diderot, Épicure, Fichte, Berkeley, Bruno, Saint-Simon | `db4d37a` |

Puis l'**audit des 37 fiches** de `5ce4129`, par tranches : `ab220e8` (A, 16 fiches),
`c091d5c` (B, 7 fiches), `2996136` (C, 11 fiches) — voir §18.4.

**Décision prise** : réécrire les notes plutôt que les supprimer. Elles restent des notes de
lecture, mais ne portent plus d'assertion factuelle non sourcée ; chaque point renvoie aux
sections qui font la preuve, et la liste de ce qu'il ne faut pas réintroduire est explicite.

### 18.3 Le piège ajouté à la liste des pièges connus

**Une fusion peut défaire un fact-check.** Réinjecter les sections d'une lignée non relue
réintroduit des affirmations que l'autre lignée avait explicitement retirées — et le pied
`Fact-check` de la fiche reste, lui, en place. Conséquence : après toute fusion,
**comparer chaque section réinjectée aux `## Notes critiques`** de la fiche, et lire un pied
`Fact-check` comme une **date**, pas comme une garantie.

### 18.4 Fait — audit des 33 fiches restantes de `5ce4129` (2026-10-29)

Les sections réinjectées sont homogènes ; l'audit a été fait par tranches, pas fiche par fiche.
**37/37 fiches auditées ; 24 corrigées ; 13 conformes.**

| Tranche | Sections | Fiches (33) | Statut |
|---|---|---|---|
| **A** — trio mécanique | `Citations marquantes` + `Courant` + `Influences` | Fourier, Renouvier, Peirce, Diogène, Renan, Spencer, Husserl, Bodin, Locke, Pyrrhon, Rawls, Russell, Kierkegaard, Hill Green, Hobbes, Soloviev | **fait** (`ab220e8`) — 12 corrigées, 4 conformes |
| **B** — prose doctrinale | `Portée et limites` + `Positions et débats` | Épicure, Foucault, Berkeley, Habermas, Merleau-Ponty, Saint-Simon, Wittgenstein | **fait** (`c091d5c`) — 4 corrigées, 3 conformes |
| **C** — assertions | `Repères` (8), `Postérité` (8), `Hubs` | Aristote, Diderot, Fichte, Bruno, Saint-Simon, Erasme, Rousseau, Platon, Spinoza, Augustin, Mill (+ Machiavel, fait) | **fait** (`2996136`) — 4 corrigées, 7 conformes |
| **D** — pieds | doublons | — | **fait** (`db4d37a`) |

Les recoupements entre tranches expliquent 34 lignes pour 33 fiches distinctes (Épicure et
Berkeley sont en B et C ; Husserl, Locke, Kierkegaard et Hobbes en A et C).

**Corrections notables** : Diogène (trois citations non attestées), Locke (citation de l'*Essai*
au mauvais livre), Russell (formule de Wittgenstein), Kierkegaard (« fondateur »), Hobbes
(« sale »), Pyrrhon (Arcésilas, Pascal), Bodin, Spencer, Husserl, Peirce, Soloviev, Fourier ;
Foucault et Habermas (superlatifs), Wittgenstein (« langage privé »), Épicure (matérialisme) ;
Rousseau (« le seul »), Spinoza (formules de Hegel), Érasme (« crible de Satan »), Bruno (dates
du procès romain).

**Méthode appliquée** : pour chaque section, un statut explicite — *sourcé* (le texte le porte),
*paraphrase signalée*, ou *retiré* (avec la raison). Les fiches corrigées portent un pied
`*Audit fusion : 2026-10-29 — …*` ; les fiches conformes sont consignées ici.

### 18.5 Après l'audit — lots suivants

1. **Spot-check des pieds `2026-09-23` — FAIT (2026-10-31, `b0bd5c5` + `b9c9bd8`)** :
   **18 citations collationnées** sur 5 fiches. Galilee 1/4 (Discorsi, Crew–De Salvio, p. 198) ;
   Machiavel **12/12** (Périès, éd. Louandre 1855, Wikisource) ; Taine 2/7 (Origines, préface et
   I.4 — « administrative » rétabli) ; Fichte 3/5 (Smith 1848 ; Kroeger 1889) ; Feuerbach 0/6
   (textes allemands absents de de.wikisource, *Thesen* inatteignables). Les citations non
   atteintes restent au statut « adossées à une source secondaire », désormais écrit au pied
   de chaque fiche. Détail des loci dans les messages de commit.
2. **S1→S3 — œuvres** (2-3 sessions) : rangs 26-60 sans œuvre, 12 par lot, ordre des liens
   entrants mesuré sur `C_Philosophes` — comptage **remesuré le 05-11** (fichiers sources
   uniques, forme enracinée `[[C_Philosophes/…]]`) : `Saint_Simon` 8, `Taine` 7,
   `Herbert_Spencer` 7, `William_James` 6, `Schelling` 6, `Feuerbach` 6, `Giordano_Bruno` 5
   (+2 hors `C_Philosophes`), `Jean_Bodin` 4 (+2), `Parmenide` 3 (+3).
   Cible : couverture **45 % → ~57 %**.
   **Fait le 31-10 (2/12)** : `Principes_connaissance_humaine_Berkeley` (1710, 74 l.,
   `88a78fe`, **5 citations** collationnées : §§3, 6, 23, 27, 51) et `Discorsi_Galilee` (1638,
   72 l., `7379542`, **4 citations** : définition, théorème II, effet d'échelle, ouverture) —
   soit **9 citations** sur les textes (Gutenberg PG 4723 ; Wikisource Crew–De Salvio).
   Couverture **45 % → 47 %**.
   **Fait le 02-11 (3/12)** : `Apophthegmes_Diogene` (80 l., `bfecd9c`, 5 citations rapportées).
   **Fait le 05-11 (5/12)** : `Nouveau_Christianisme` (1825, 93 l., `b5f7fff`, **6 citations
   collationnées** sur le texte de 1825 — Wikisource FR) et `Les_Origines_de_la_France_contemporaine`
   (1875-1894, 93 l., `2c30155`, **6 citations collationnées** sur le t. 1 — Wikisource FR,
   éd. Hachette 1909). Couverture **47 % → 51 %** (83/160), **77** penseurs sans œuvre.
   Chaque œuvre a reçu 3 liens entrants et ses retours.
   *Reste : 7 œuvres pour boucler S1. Le* Dialogo *italien de Galilee se lit mal sur
   it.wikisource (pages transcluses, corps vide) — passer par Favaro ou une traduction
   ouverte. Candidats suivants, par accessibilité du texte primaire : `Herbert_Spencer`
   (Gutenberg), `William_James` (Gutenberg), `Feuerbach` (fr `Essence du Christianisme`,
   33 sous-pages), `Giordano_Bruno` (it, éd. Gentile déjà localisée), `Jean_Bodin` (fr,
   *Six Livres de la République*, sous-pages numérotées) ; `Schelling` (allemand) et
   `Parmenide` (fragments grecs) à traiter par sources secondaires assumées.*
   **Fait le 13-11 (7/12)** : `Pragmatism_James` (*Pragmatism*, 1907, **119 l.**, **13 citations
   collationnées**) — voir §24. `Herbert_Spencer` était déjà couvert par
   `First_Principles_Spencer` (`b064418`, 05-11), que le décompte de cette liste n'intégrait pas :
   **le « 5/12 » des docs était donc déjà faux avant cette session**. Couverture **51 % → 53 %**
   (88/165), **77** penseurs sans œuvre.
   **Fait le 15-11 (8/12)** : `Essence_du_christianisme_Feuerbach` (1841, **117 l.**, **15 citations
   collationnées**) — voir §25. Couverture **53 % → 53 %** (89/165), **76** penseurs sans œuvre.
   **Fait le 16-11 (9/12)** : `Giordano_Bruno` (*Dialoghi metafisici*, **141 l.**, **16 citations
   collationnées** sur l'édition Gentile, Laterza, 1925) — voir §26. Couverture **54 % → 56 %**
   (95/168) dont **3 faux positifs** (Cues, Ficin et Parménide ne sont comptés que parce que la
   fiche d'œuvre les mentionne) : la couverture réelle est **92/168 (55 %)**.
   **Fait le 24-11 (10/12)** : `D_Oeuvres/Jean_Bodin/Jean_Bodin.md` (*Les Six Livres de la
   République*, **1re édition française, Paris, Jacques du Puys, 1576**, **161 l.**, **12 citations
   collationnées mot à mot sur l'image** de l'exemplaire BnF Gallica `btv1b86268103`) — voir §30.
   Au passage : la définition de la souveraineté est **livre I, ch. IX, f. 125** et non « I, 1 »
   (corrigée dans la fiche de l'auteur). Couverture **95/168 → 96/168 (57 %)**, dont les 3 mêmes
   faux positifs : réelle **93/168 (55 %)** ; **93** fiches d'œuvre ; **72** penseurs sans œuvre.
   *Reste : **2 œuvres** pour boucler S1 — `Schelling` (allemand) et `Parmenide` (fragments
   grecs), à traiter par sources secondaires assumées (le texte primaire n'est pas librement
   atteignable en collation mot à mot).*
3. **Creusements restants** : le filtre dur (≤ 92 l., sans `Postérité`, inchangée depuis
   septembre) ne laisse que `Malebranche` (87), `Nicolas_de_Cues` (92), `Robert_Owen` (88),
   `Xenophon` (86) — à confirmer par `git log -1` avant d'écrire.
   **Recoupé le 24-11** (remesure `wc -l` + `git log -1`) : `Malebranche` **86 l.**, dernière
   modif **2026-09-13** ; `Xenophon` **85 l.**, **2026-09-15** — les deux seules vraiment
   inchangées depuis septembre, donc **les vraies candidates**. `Robert_Owen` 88 l. (**11-05**) et
   `Nicolas_de_Cues` 91 l. (**11-16**) ont bougé en novembre : **faux positifs du filtre**, à ne
   reprendre qu'avec une raison de fond, pas au seul compteur de lignes.
4. **Hétérogénéité de gabarit** : 86 fiches sans `## Postérité` (les deux lignées n'avaient
   pas le même gabarit). Ce n'est **pas** une dette de profondeur ; décision à prendre —
   normaliser (coût élevé, gain faible) ou documenter comme assumé.
   **→ DÉCISION PRISE le 2026-11-13 : documenté comme assumé.** Le chiffre est remesuré :
   **98 fiches sans `## Postérité`** — 90 dans `C_Philosophes/` (sur 141) et 8 dans
   `F_Auteurs_Contemporains/` (sur 8) — et non 86. `depth_metrics.py` → **0 sous seuil** : la
   section `## Postérité` est un **plus éditorial**, pas un critère de profondeur. La normalisation
   n'est donc pas une dette : elle reste possible au fil de l'eau, au rythme où une fiche est
   enrichie pour un autre motif, mais elle n'a pas lieu d'être un chantier.

### 18.6 Garde-fous de session

```bash
python3 scripts/verify_links.py                 # 407 / 7 216 / 0 cassé / 0 fuite
python3 scripts/verify_links.py --bidirectional # « OK ✓ » (0 manquante)
python3 scripts/depth_metrics.py                # TOTAL sous seuil : 0
python3 scripts/citation_check.py               # 0 erreur, 0 avertissement
python3 scripts/artifact_check.py               # 0
python3 scripts/build_index.py --check          # INDEX.md à jour
```

**Rappel** : aucun chiffre de ce fichier ne se reprend sans le remesurer ; une consigne de doc
se remesure comme un fait (cf. §18.2, et le piège `Machiavel`/`## Postérité` de septembre).

## 19. SESSION 2026-11-06 — revue de véracité du lot du 05-11

Contrôle des deux fiches d'œuvres créées le 05-11 : les **12 citations** ont été recollationnées
mot à mot sur les textes primaires (Wikisource FR), et les affirmations de structure, de
pagination et d'édition ont été remesurées sur les pages de titre de l'édition.

| Contrôle | Résultat |
|---|---|
| Citations `Nouveau Christianisme` | **6/6** verbales — 5 déjà exactes ; citation 6 corrigée (« il *était* » → « il *a été* ») |
| Citations `Les Origines` (t. 1) | **6/6** verbales — le désaccord initial venait du marqueur de note `[25]` |
| Formule « L'âge d'or » | **0 occurrence** dans le *Nouveau Christianisme* → statut « attribué » confirmé |
| Pagination des *Origines* | p. 3 / 20 / 43 / 93 / 133 / 265 ✓ ; thèse de centralisation = ch. IV, § V « Le roi », **p. 121** |
| Structure en volumes | La Révolution = **vol. 3-8** (et non 5-8) ; cartographie relevée sur les pages de titre |
| Nombre de volumes | **onze** (catalogue Hachette, « index général des onze volumes », 1914) — « Six volumes » de `C_Philosophes/Taine.md` corrigé |
| Édition du *Nouveau Christianisme* | le texte collationné est celui des *Œuvres* (Dentu, 1869, p. 99-192) : le pied de fiche était inversé, corrigé |

**Pièges ajoutés** (à reporter dans `VERIFICATION.md`) :

- **Un écart d'un mot passe pour un écart de fond.** « parce que jusqu'à cette époque il *était*
  supérieur » (fiche) contre « … il *a été* supérieur » (source) : la collation « mot à mot »
  échoue sur un seul verbe. Comparer caractère à caractère, pas à l'œil.
- **Les marqueurs de note faussent la collation.** Le `[25]` posé après « administrative » dans
  le texte Wikisource fait échouer une recherche par sous-chaîne : le neutraliser avant de
  conclure à un écart de citation.
- **La typographie de la transcription n'est pas le texte.** Espaces insécables et apostrophes
  courbes produisent des désaccords apparents : normaliser **avant** de conclure.
- **Une fiche d'œuvre et sa fiche d'auteur doivent concorder sur les faits.** La fiche d'œuvre
  annonçait « onze volumes » pendant que la fiche d'auteur annonçait « Six volumes » : créer une
  fiche ne dispense pas de relire la fiche liée.
- **Un artefact de texte peut passer tous les garde-fous.** `artifact_check.py` n'a pas vu
  « cartes deonado le Comité ecclésiastique » : le contrôle de veracité reste humain.
- **Collationner un extrait ne suffit pas à attester une édition.** Le texte Wikisource du
  *Nouveau Christianisme* est la réimpression des *Œuvres complètes* (Dentu, 1869) qui porte la
  page de titre de 1825 : écrire « source primaire : 1825 » était faux même si les citations
  étaient exactes.
- **Coller un extrait de recherche n'est pas une preuve** : la formule « L'âge d'or » n'a été
  retenue qu'après ouverture de la source, et la formulation attestée retenue (épigraphe du
  *Producteur*) reste au statut « rapporté » — le journal n'a pas été ouvert.

## 20. SESSION 2026-11-06 (2ᵉ session) — création de la fiche John Dewey

John Dewey (1859-1952) était **absent du coffre** : 12 mentions de son nom traînaient dans le
vault, dont 2 désignant l'**homonyme** Melvil Dewey (classification décimale, 1876). Création
d'une fiche penseur **et** de sa fiche d'œuvre, avec le maillage complet (règle 2).

| Élément | Contenu |
|---|---|
| `C_Philosophes/John_Dewey.md` | **114 l.**, **6 citations collationnées** (PG 852, 25172, 37423, 71000) ; biographie sur la « Short Chronology » de la SEP (Hildebrand, rév. 2024-03-31) |
| `D_Oeuvres/Democracy_and_Education/` | **97 l.**, **7 citations collationnées** sur le texte intégral (Gutenberg PG 852, 842 487 o) |
| Mentions → liens | **11 wikilinks** posés dans `Peirce`, `William_James`, `Rorty`, `Habermas`, `Russell`, `Verite`, `Ecologie_Politique` — **2 mentions exclues** (`D_Alembert.md` = Melvil Dewey) |
| Retours de hubs | `Verite`, `Progres`, `Methode`, `Epistemologie`, `Ethique` (nouvelle section « Le XXe siècle : la démocratie comme mode de vie »), `Philosophie_Politique`, `Ecologie_Politique`, `05_XIXe_Siecle/periode`, `06_Xxe_Siecle/periode` |
| Réciprocités d'œuvre | `Peirce`, `James`, `Rorty`, `Marx` pointent désormais vers *Democracy and Education* — la règle « hub → penseur ⇒ retour exigé » l'impose |
| Couverture œuvre ↔ penseur | **83/160 (51 %) → 87/161 (54 %)** |

**Un défaut trouvé sur la fiche neuve elle-même** : la formule « l'avance de l'éthique et de
l'esthétique », attribuée à *The Public and Its Problems* (1927), est **absente de l'ouvrage**
(0 occurrence de « aesthetic », PG 71000). Elle est remplacée par une citation collationnée du
même livre — « Progress is not steady and continuous. Retrogression is as periodic as advance. »
(ch. I « Search for the Public », occurrence unique). Rappel du piège « une formule de mémoire
peut n'exister dans aucun texte » : **compter l'occurrence avant de propager**.

**Ce qui a été vérifié à l'ouverture** : les 6 citations de la fiche penseur et les 7 de la fiche
œuvre sont verbatim et présentes **une seule fois** chacune dans leur source ; la formule sur
Hegel (« an immense release, a liberation », FAE LW5:153) et la citation de James (« a new
direction and quality », FAE LW5:157) sont attestées par la SEP ; le décompte « quarante livres
et quelque sept cents articles » est celui de la SEP ; la thèse de 1884 sur Kant est signalée
comme **perdue**, et Melvil Dewey comme homonyme.

**Ce qui n'est pas collationné** (et le reste) : *Human Nature and Conduct* (PG 41386),
*Experience and Education*, *Logic: The Theory of Inquiry* — aucune citation n'en est tirée ;
le lieu, l'éditeur et l'année de la première édition de *Democracy and Education* restent au
statut « rapporté » (la transcription Gutenberg n'a ni page de titre ni pagination).

**Mesures** : `verify_links` 409 fichiers / 7 270 liens / 0 cassé / 0 fuite ; `--bidirectional` OK ;
`depth_metrics` 0 ; `citation_check` 0/0 ; `artifact_check` 0 ; `build_index --check` à jour ;
`coverage_report` 413 fichiers / 6 864 liens, couverture **87/161 (54 %)**.

⚠️ **Session concurrente** : le worktree principal portait des modifications **non commitées** du
lot Spencer (`05_XIXe_Siecle/periode.md`, `C_Philosophes/Herbert_Spencer.md`, `INDEX.md` +
`D_Oeuvres/First_Principles_Spencer/` non suivi). Elles ont été **mises de côté par `git stash`
avant la fusion, puis restaurées** : le diff Spencer est intact et `INDEX.md` a été régénéré.

## 21. SESSION 2026-11-06 (3ᵉ session) — lot Spencer soldé, porte de qualité

Le seul travail resté non commité — le brouillon du lot Spencer du 05-11 — a été repris,
collationné et commité ; puis les garde-fous, jusque-là lancés **à la main**, ont été enchaînés
dans un script unique et **branchés sur l'intégration continue**.

| Élément | Contenu |
|---|---|
| `D_Oeuvres/First_Principles_Spencer/` | **89 l.**, **6 citations collationnées** (Gutenberg PG 55046) ; structure reconstruite d'après la table des matières de l'édition 1863 (Partie I : 5 chapitres ; Partie II : 17) |
| Défauts corrigés | **3** : localisations fausses (2 citations en **ch. I § 41** et **ch. I § 40**, pas « ch. II § 43/§ 42 »), majuscule initiale abaissée, section « Structure » restée en `…` |
| Postérité corrigée | la paternité de « survival of the fittest » est celle de **Spencer**, non de Darwin (SEP) ; les 2 « Spencer » de l'*Origine* de 1859 sont **Lord Spencer** (PG 1228) |
| `scripts/quality_gate.py` | **point d'entrée unique** : enchaîne les 7 garde-fous, sort en code ≠ 0 dès qu'un seul échoue ; testé en négatif (lien cassé → 4 portes fermées, code 1 ; casse incorrecte → porte fermée) |
| `.github/workflows/quality.yml` | la porte est rejouée à **chaque push sur `main` et à chaque PR** ; badge dans le README |

**Premier run de la CI — ce qu'elle a trouvé que macOS ne pouvait pas voir** : le runner
Linux a signalé des liens cassés là où la machine de travail (système de fichiers **insensible
à la casse**) voyait « AUCUN lien cassé ». Trois liens pointaient vers `Zenon_de_Kition` avec
un **k minuscule** (`Seneque`, `Epictete`, `Marc_Aurele`) : ils résolvaient sur macOS et
étaient cassés pour quiconque clone sur Linux. Corrigés, et une **7ᵉ porte — « casse des
liens »** — a été ajoutée à `quality_gate.py` pour que l'écart soit visible aussi en local.

**Ce que la porte garantit** : liens cassés, fuites `wiki/`, retours hub → penseur manquants,
fiches sous le seuil de profondeur, citations douteuses, artefacts de texte et `INDEX.md` périmé
font désormais **échouer le build** au lieu d'attendre la prochaine relecture.

**Ce qu'elle ne garantit pas** : la **véracité des faits**. Un garde-fou mécanique voit un lien
cassé, pas une formule inventée ni une localisation fausse : le contrôle humain reste
nécessaire (`VERIFICATION.md`, « Pièges connus »).

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 410 fichiers / 7 293
liens / 0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur **87/161 (54 %)**.

## 22. SESSION 2026-11-06 (4ᵉ session) — création de la fiche Osho

Osho (Bhagwan Shree Rajneesh, 11 déc. 1931 – 19 janv. 1990) était **absent du coffre** : le `grep`
sur tout le dépôt ne renvoie **aucune mention** de son nom. Fiche créée, avec le maillage complet
(règle 2) et les citations statuées une à une.

| Élément | Contenu |
|---|---|
| `C_Philosophes/Osho.md` | **120 l.** ; **3 citations collationnées** + **6 citations reproduites par une source secondaire** |
| Source primaire | la **bibliothèque officielle** OSHO International Foundation (`shop.osho.com`) : extraits **intégraux** de *Freedom* et de *The Book of Secrets* (dont le **chap. 33**, localisé par l'éditeur) |
| Maillage (hub → penseur) | 10 hubs : `06_Xxe_Siecle/periode`, `07_Contemporain/periode`, `A_Grege_Traditions/Indienne/periode`, `B_Disciplines/Philosophie_de_lEsprit`, `B_Disciplines/Ethique`, `E_Concepts/Liberte`, `E_Concepts/Conscience`, `E_Concepts/Examen_de_vie`, `E_Concepts/Authenticite`, `E_Concepts/Methode` |
| Réciprocités de penseurs | `William_James` (le mot « océanique ») · `Peter_Sloterdijk` (disciple à Pune 1978-1980, « Wittgenstein des religions ») |
| Défaut écarté | la citation « Vous êtes coincés dans la tête… » de la notice FR est en **Référence nécessaire** — reprise **interdite** |
| Divergences signalées | 751 (EN) / 750 (FR) malades à The Dalles · 600 (FR) / 650 (EN) titres · date d'origine de *Freedom* non recoupée |
| Couverture œuvre ↔ penseur | **87/162 (53 %)** — Osho n'a pas encore d'œuvre liée |

**Méthode à retenir** — quand un texte primaire est inaccessible (osho.com sous Cloudflare,
éditions imprimées non libres), la **bibliothèque de l'éditeur** est une voie de collation
légitime : elle publie des extraits intégraux du texte, avec parfois le **repère de chapitre**
(ici « Chapter 33 »). Le reste est déclaré « reproduit par une source secondaire », avec la
référence précise — jamais de citation nue.

**Suite** : `D_Oeuvres/Livre_des_secrets/` (Albin Michel) et `D_Oeuvres/Freedom/` — les deux
œuvres sont sourcées et collonnables, et ouvriraient la couverture d'Osho.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 411 fichiers / 7 323 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur **87/162 (53 %)**.

## 23. SESSION 2026-11-12 — création de la fiche Jack Kerouac

Kerouac (12 mars 1922 – 21 octobre 1969) était **absent du coffre** : le `grep` sur tout le dépôt
ne renvoyait qu'**une mention** de son nom, dans la fiche d'œuvre *Une saison en enfer* (Rimbaud,
« a nourri la prose de Faulkner, de Kerouac et de Beckett »). Fiche créée, maillage complet.

| Élément | Contenu |
|---|---|
| `C_Philosophes/Jack_Kerouac.md` | **112 l.** ; **4 citations collationnées** + **3 reproduites par des sources secondaires** |
| Sources primaires accessibles | texte intégral de la partie I d'*On the Road* (liternet.bg) ; *Essentials of Spontaneous Prose* (UPenn, litkicks) ; *Belief and Technique for Modern Prose* (liste des 30 points) ; entretien *Paris Review* n° 43 (1968) |
| Maillage (hub → penseur) | 8 hubs : `06_Xxe_Siecle/periode`, `A_Grege_Traditions/Indienne/periode`, `B_Disciplines/Litterature`, `E_Concepts/Musique`, `Liberte`, `Authenticite`, `Methode`, `Nature` |
| Liens penseurs | Proust (« Like Proust be an old teahead of time », 1959 ; Ginsberg sur la méthode d'association) · Rimbaud (les « Visions of… » comme tournant rimbaldien, Lane 2017) · Nietzsche (trace textuelle dans *On the Road* I,1) · Siddhartha Gautama (bouddhisme 1953-1958) |
| Effet de bord | le lien vers `Arthur_Rimbaud` faisait passer cette fiche de 7 à 8 citations, donc la cible de profondeur de 50 à 80 l. : **fiche complétée de 52 à 81 l.** (sections « Idées clés — développement », « Réception », « Débats », « Notes personnelles » ; biographie reprise sur Britannica et la notice FR) |
| Divergences signalées | benzedrine du rouleau (site officiel) vs café (Cunnell 2007) · *Some of the Dharma* 1997 ou 1999 · *The Dharma Bums* daté 1959 par la nécrologie du *Times* (1958) · annulation du mariage Parker 1945 ou 1948 |
| Citation écartée | « I'm not a beatnik. I'm a Catholic » n'a **pas** de référence primaire : donnée comme formule rapportée, avec le site officiel pour seule attestation |

**Méthode à retenir** — les textes de Kerouac sont sous droits : la collation porte sur des
**reproductions intégrales** accessibles (partie I d'*On the Road*, essais de poétique, entretien
de la *Paris Review*), et tout le reste est déclaré « reproduit par une source secondaire » avec sa
référence. Le mythe du rouleau (trois semaines, Benzedrine, 120 pieds) est confronté à l'édition
savante de 2007 (Cunnell) : la fiche distingue le récit légendaire et l'état du texte.

**Suite** : `D_Oeuvres/On_the_Road/` (rouleau de 1951 et édition Viking de 1957) — aucune œuvre de
Kerouac n'est aujourd'hui liée ; couverture œuvre ↔ penseur **87/165 (52 %)**.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 416 fichiers / 7 470 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (690 l.).

---

## 24. SESSION 2026-11-13 — création de la fiche d'œuvre *Le Pragmatisme* (William James)

James (1842-1910) était le dernier auteur majeur de la série S1 encore sans œuvre liée : sa fiche
ne pointait que vers *Démocratie et éducation*, qui est l'œuvre de Dewey. La session applique la
règle de sortie de la série (une œuvre par session, citations collationnées mot à mot sur le texte
primaire) et tranche au passage la question de gabarit laissée ouverte en §18.5.4.

| Élément | Contenu |
|---|---|
| `D_Oeuvres/Pragmatism_James/Pragmatism_James.md` | **119 l.** ; **13 citations collationnées mot à mot** |
| Sources primaires | texte intégral de Project Gutenberg **PG 5116** (5 521 l.) **et** exemplaire imprimé Longmans, Green & Co., 1907 (« New impression » 1908, Internet Archive `pragmatismanewna00jameuoft`) : OCR **+ images** |
| Pagination | relevée sur l'**exemplaire**, pas sur la transcription : préface p. vii, conferences p. 3 → 301 ; **11 folios vérifiés sur l'image** (x, xi, xii, 10, 11, 12, 53, 63, 64, 200, 300) |
| Structure | découpage complet d'après le **sommaire imprimé** (p. x-xii) : les 8 conférences et leurs sous-titres, avec la cote de page de chaque section |
| Maillage (hub → penseur) | 5 penseurs : James, Peirce, Dewey, Rorty, Renouvier — **retours posés dans les 5 fiches** ; 2 concepts (`Vérité`, `Méthode`, retours posés) ; 4 disciplines ; 1 période |
| Liens entrants | **7** (au-dessus du minimum de 3) |
| Postérité | sourcée SEP : « William James » (Russell Goodman, rév. 2021-11-03) et « Charles Sanders Peirce » (rév. 2021-02-11) |

**Méthode à retenir — la double collation.** La transcription Gutenberg donne le texte, mais **aucune
pagination** : elle ne permet pas de situer une citation dans l'édition. Le scan Internet Archive
donne la pagination, mais son OCR est fautif (« veri-fication », « ysdid-ation », « can not ») et son
ordre de lecture entre les deux colonnes de la p. 12 est incohérent. La méthode qui fonctionne :
**collationner sur la transcription**, **paginer sur l'OCR**, puis **vérifier les folios sur l'image**
de l'exemplaire — l'offset `feuille = page + 15` a été confirmé sur 5 pages avant d'être utilisé
pour les 13 citations. C'est ce qui a permis de corriger une erreur d'attribution : la phrase
« The trail of the human serpent is thus over everything » est en **lecture II, p. 64** — et non
en lecture I, où l'on incline à la ranger.

**Divergence signalée** : le sommaire **imprimé** porte « **A** Pragmatism's Conception of Truth »
(lecture VI, p. xii) ; la transcription Gutenberg donne « Pragmatism's Conception of Truth ». La
fiche cite le sommaire imprimé et signale l'écart.

**Décision de gabarit (§18.5.4)** : les **98** fiches sans `## Postérité` — 90 dans
`C_Philosophes/`, 8 dans `F_Auteurs_Contemporains/`, et non 86 comme l'annonçaient les docs — sont
**documentées comme assumées**. `depth_metrics.py` → 0 sous seuil : la section est un plus
éditorial, pas un critère de profondeur. Le chiffre « 86 » des docs était périmé.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 417 fichiers / 7 499 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (691 l.) ; couverture œuvre ↔ penseur
**88/165 (53 %)**, 77 penseurs sans œuvre.

**Suite** : série S1, **5 œuvres restantes** — `Feuerbach` (*L'Essence du christianisme*, fr),
`Giordano_Bruno` (it), `Jean_Bodin` (fr), `Schelling` (allemand), `Parmenide` (fragments grecs).

---

## §25 — Session 8 (2026-11-14) — deux fiches d'œuvre + Edward S. Herman

Les **deux** chantiers ouverts par la session précédente sont livrés dans la même journée.

### Fiche d'œuvre 1 — *L'Essence du christianisme* (Feuerbach, 1841)

| | |
|---|---|
| Fichier | `D_Oeuvres/Essence_du_christianisme_Feuerbach/Essence_du_christianisme_Feuerbach.md` — **148 l.** *(fiche fusionnée le 15-11 : voir §28)* |
| Sources primaires | **12 citations collationnées mot à mot** sur le texte intégral de la **traduction française de 1864** (Joseph Roy, « traduction de l'allemand, avec autorisation de l'auteur », A. Lacroix, Verboeckhoven & Cie, Paris) — fac-similé Internet Archive `Feuerbach - Essence du Christianisme, 1864.pdf` (407 pages), texte relu sur Wikisource (qualité 100 %) — **22 citations après fusion** |
| Pagination | **pagination imprimée** de l'exemplaire de 1864, reconstituée par recoupement : offset constant *page imprimée = page du fac-similé − 11*, vérifié sur l'ensemble des 407 pages |
| Structure | découpage complet : Préface de la 2e éd. (p. i-xix), Introduction (chap. I p. 21-34, chap. II p. 35-58), **première partie** « essence vraie, c'est-à-dire anthropologique » (p. 59-205, chap. III-XVIII), **deuxième partie** « essence fausse, c'est-à-dire théologique » (p. 225-320, chap. XX-XXVIII), Notes (p. 321-) — chaque chapitre avec sa cote |
| Maillage | 3 penseurs (Feuerbach, Marx, Engels — **retours posés dans les 3 fiches**) ; 4 concepts (Aliénation, Mystère, Conscience, Histoire) ; 4 disciplines ; 1 période ; 1 courant |
| Liens entrants | **4** |

**Divergences signalées** : (1) la traduction française collationnée correspond au **texte allemand
révisé de 1843** (elle contient la « Préface de la seconde édition »), non à la 1re édition de 1841 —
les formules sont donc à dater de 1843 lorsqu'on cite cette édition ; (2) le **titre du chapitre XIII
est tronqué dans l'exemplaire** (« LE MYSTÈRE DE LA PREMIÈRE ») : il est cité tel quel, sans
reconstitution ; (3) le mot « **projection** » ne figure **pas** dans le texte collationné — la thèse
y est formulée en termes d'**objectivation**, d'**aliénation** et d'**hypostase** ; la « projection »
est une qualification de la postérité, à marquer comme telle.

> **Fiche fusionnée le 2026-11-15 (§28)** : une seconde session a créé, en parallèle, sa propre
> fiche *L'Essence du christianisme*, collatée sur **la même source** (édition française de 1864,
> même offset `folio = scan − 11`). Les deux versions ont été **fusionnées en une seule fiche à
> 22 citations** (15 + 7 uniques), la structure complète et la postérité sourcée SEP étant
> conservées. Les **22 citations** ont été revérifiées mot à mot contre le corpus paginé après
> fusion : **22/22 présentes une seule fois**, dont deux qui chevauchent une charnière de page
> (p. 29→30 et p. 59→60).

### Fiche d'œuvre 2 — *Syntactic Structures* (Chomsky, 1957)

| | |
|---|---|
| Fichier | `D_Oeuvres/Syntactic_Structures_Chomsky/Syntactic_Structures_Chomsky.md` — **115 l.** |
| Sources primaires | **10 citations** : 2 collationnées sur le texte primaire (p. 15, lors de la session précédente), 8 relevées sur la **couche texte de la 2e édition Mouton de Gruyter 2002** (introduction de D. W. Lightfoot), fac-similé Internet Archive `NoamChomskySyntcaticStructures` |
| Pagination | la 2e édition **conserve la pagination de 1957** : offset *folio imprimé = page PDF − 17*, vérifié sur les pages 5, 11, 13, 15, 16, 17, 49, 106, 107 |
| Structure | sommaire intégral de l'édition : Preface p. 5 → 1. Introduction p. 11 → 2. The Independence of Grammar p. 13 → … → 10. Summary p. 106 → Appendices p. 109 et 111 → Bibliography p. 115 |
| Maillage | 1 penseur (Chomsky — **retour posé**) ; 4 concepts (Langage, Idée innée, Tabula rasa, Vérité) ; 3 disciplines ; 2 courants ; 1 période |
| Liens entrants | **3** (Chomsky, `Langage`, `Noam_Chomsky`) |

**Réserve de méthode assumée** : le livre est sous copyright et aucune édition imprimée n'est
librement accessible ; le scan de 1966 disponible est une **reproduction d'image sans couche texte**
(non lisible par les outils du coffre). La collation a donc porté sur une **couche de reconnaissance
optique**, dont les artefacts (« thai » pour *that*, « m particular » pour *in particular*, « lo » pour
*to*) ont été corrigés explicitement, le **fond** des phrases n'ayant pas été modifié. Les deux
citations de la p. 15, déjà collationnées sur le texte primaire, sont **cohérentes** avec cette couche
texte — contrôle de vraisemblance, pas collationnement sur l'original.

### Fiche d'auteur — Edward S. Herman

`F_Auteurs_Contemporains/Edward_S_Herman.md` (**9ᵉ** auteur contemporain) — **6 citations collationnées**
sur « The Propaganda Model Revisited » (*Journal of Communication*, 1994 ; reedition Jus Semper Global
Alliance, 2020) + **1 reproduite** (l'hommage de Chomsky via *The Independent*).

**Divergence corrigée** : Herman est né le **7 avril 1925** à Philadelphie et mort le **11 novembre
2017** à Penn Valley (Pennsylvanie), d'un cancer de la vessie. Les résumés qui donnent « 1938-2020 »
sont faux. Il a été **professeur émérite de finance à la Wharton School** (Université de Pennsylvanie,
à partir de 1958) et a enseigné à l'Annenberg School for Communication — et non à l'UMass Amherst.
**Réciprocité** : `Noam_Chomsky` ↔ `Edward_S_Herman` posée dans les deux sens.

**Point de méthode** : le débat **Srebrenica (1995) / Rwanda (1994)** est rapporté comme **position de
l'auteur**, jamais comme fait établi — le coffre ne tranche pas ce débat, et la notice de référence
(qui le classe parmi les « Historical negationists ») est signalée comme non fiable.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 421 fichiers / 7 608 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (**697 l.**) ; couverture œuvre ↔ penseur
**90/167 (53 %)**, 77 penseurs sans œuvre.

**Suite** : `Manufacturing Consent` (1988) — l'œuvre d'œuvre de Herman ; texte non librement
accessible, et le traitement du débat Srebrenica/Rwanda demanderait une décision éditoriale
explicite. Restent **4 œuvres de S1** (`Giordano_Bruno` it, `Jean_Bodin` fr, `Schelling` de,
`Parmenide` fragments grecs) et les **4 creusements** restants (`Malebranche` 86 l.,
`Nicolas_de_Cues` 91 l., `Xenophon` 85 l., `Robert_Owen` 88 l. — inchangés depuis septembre).


## §26 — Session 9 (2026-11-14) — création de la fiche Friedrich Hayek

| | |
|---|---|
| Fichier | `C_Philosophes/Friedrich_Hayek.md` — **122 l.** |
| Citations | **9 collationnées mot à mot** + **1 reproduite par source secondaire** |
| Sources | *The Road to Serfdom* (1944, éd. Routledge) : p. 19, 30 n. 1, 36, 37, 54, 75, 84 n. 1 · « The Use of Knowledge in Society » (*AER* 35/4, 1945) : p. 519, 526 · *Law, Legislation and Liberty* vol. 2 (1976) p. 136 (via Johnston 1997, Sowell 2007) |
| Maillage | 6 hubs · 3 concepts · 5 réciprocités de penseurs (Mill, Spencer, Rawls, Dewey, Marx) |
| Couverture | œuvre ↔ penseur 90/167 (53 %) → **91/168 (54 %)** |

**La méthode — la double collation** : Hayek n'était **pas** dans le coffre (5 mentions en
passing, aucune fiche). Le texte intégral de *The Road to Serfdom* est **librement téléchargeable**
(Internet Archive, `in.ernet.dli.2015.97402`, 190 pages de scan) : le `_djvu.xml` donne la
pagination — offset constant **page imprimée = page du scan − 9**, feuille *n* = scan *n+1* — mais
son OCR est bruité (« Rule op Law », « Misea »). La voie qui fonctionne : **localiser sur l'OCR,
puis relire chaque citation sur l'image de la page** (feuilles 27, 38, 44, 45, 62, 83, 92). Deux
précisions conservées : le passage de la p. 30 est en **note 1** (et non dans le corps du texte),
et la p. 84 porte la note qui renvoie à *Principles of Political Economy* de Mill.

**Le piège de la citation virale** : la formule « the concept of 'social justice' has been the
trojan horse through which totalitarianism has entered » qui circule n'est pas le texte de Hayek :
il écrit « the **aspiration** for social justice **has been** the Trojan Horse through which
totalitarianism has entered » (*Law, Legislation and Liberty*, vol. 2, 1976, p. 136). La
banalisation a déplacé « aspiration » en « concept ». L'ouvrage étant sous copyright, la citation
est au statut « reproduite par source secondaire » (Johnston 1997 p. 82 ; Sowell 2007 p. 149).

**L'effet de bord — Spencer** : la filiation Spencer → Hayek était affirmée comme « rapportée »
dans `Herbert_Spencer` et dans la fiche d'œuvre *First Principles*. La collation ne trouve
**aucune mention de Spencer** dans *The Road to Serfdom* ni dans « The Use of Knowledge in
Society » (0 occurrence) : le statut « rapporté » est **conservé et justifié**, le lien est
sourcé des deux côtés, et la fiche `Friedrich_Hayek` le signale explicitement.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 422 fichiers / 7 645 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (**699 l.**) ; couverture œuvre ↔ penseur
**91/168 (54 %)**, 77 penseurs sans œuvre.

**Suite** : la fiche d'œuvre ***The Road to Serfdom*** (1944) — le texte est **intégralement
libre**, la fiche est réalisable avec collation mot à mot et pagination vérifiée ; et **Mises**,
le mentor, toujours absent du coffre : l'école autrichienne reste un trou structurel.


## §27 — Session 10 (2026-11-14) — création de la fiche d'œuvre *The Road to Serfdom*

| | |
|---|---|
| Fichier | `D_Oeuvres/Road_to_Serfdom_Hayek/Road_to_Serfdom_Hayek.md` — **214 l.** |
| Citations | **16 collationnées mot à mot** (chaque page relue sur l'image du fac-similé) |
| Source | *The Road to Serfdom*, George Routledge & Sons, **1re éd., mars 1944** (fac-similé Internet Archive `in.ernet.dli.2015.97402`) |
| Pages citées | Préface v-vi · I 9 · II 19 · III 30 n. 1 · IV 36 · V 43 · VI 54 · VII 75 · VIII 84 n. 1 · IX 90 · X 101 · XI 114 · XII 125 · XV 165 · Conclusion 177 |
| Maillage | 5 réciprocités de penseurs (Mill, Dewey, Spencer, Rawls, Marx) · 4 concepts (Justice, Liberté, Connaissance, Pouvoir) |
| Couverture | œuvres 90 → **91** ; couverture œuvre ↔ penseur **91/168 (54 %)** |

**La méthode — collationner sur l'image, paginer sur l'image** : le `_djvu.xml` du fac-similé
donne la pagination et l'OCR le texte, mais l'OCR est bruité (« Rule op Law », « Misea ») et
**faux sur le sommaire** : il donnait « 33 » pour le début du ch. IV, l'image imprimée donne
**32**. La structure de l'œuvre est donc reprise du sommaire imprimé vérifié sur l'image
(p. vii-viii) : 15 chapitres, Introduction p. 1, Conclusion p. 177, Note bibliographique p. 179,
Index p. 181.

**Le piège majeur — le foliotage du fac-similé n'est pas régulier** : le décalage entre la page du
scan et la page imprimée vaut **9** jusqu'à la p. ~154, puis **7** à partir de la p. ~163 (deux
feuilles manquent dans la numérisation, entre les p. 155 et 163). Toute pagination a donc été
**lue sur l'image**, jamais déduite par calcul — et l'affirmation « décalage constant de 9 »
portée par la fiche Hayek (9ᵉ session) a été **corrigée dans les deux fiches**.

**Vérifié aussi** : la page de titre (« First Published March 1944 », « Reprinted April 1944 »,
« Reprinted June 1944 », « Reprinted Popular Edition October 1944 », dédicace « TO THE SOCIALISTS
OF ALL PARTIES », imprimeur Butler & Tanner Ltd., Frome and London) et la signature de la
Préface (« London School of Economics, Cambridge, December, 1943 »), qui rappelle l'article
d'origine : « Freedom and the Economic System », *Contemporary Review*, avril 1938, reprint en
*Public Policy Pamphlets* (University of Chicago Press, 1939).

**Un effet de bord de la couverture** : la 9ᵉ session avait fait passer la couverture de
90/167 à 91/168 — un **faux positif** : Hayek était compté comme « avec œuvre » parce que la
fiche d'œuvre *First Principles* le cite. Il a désormais une œuvre **réelle** ; le compteur ne
bouge pas (91/168), mais le total des œuvres passe de 90 à **91**.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 423 fichiers / 7 680 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (**700 l.**).

**Suite** : **Mises**, toujours absent du coffre — l'école autrichienne reste un trou structurel.
Restent les **4 œuvres de S1** (`Giordano_Bruno` it, `Jean_Bodin` fr, `Schelling` de,
`Parmenide` fragments grecs).

---

## 28. SESSION 2026-11-15 — création de la fiche d'œuvre *L'Essence du christianisme* (Feuerbach)

Feuerbach (1804-1872) était le penseur le plus cité de la file S1 qui restait sans œuvre : sa fiche
renvoie à *Essence* paragraphe par paragraphe, sans qu'aucune fiche d'œuvre n'existe. La session applique la règle de
sortie de la série (une œuvre par session, citations collationnées mot à mot sur le texte primaire).

| Élément | Contenu |
|---|---|
| `D_Oeuvres/Essence_du_christianisme_Feuerbach/Essence_du_christianisme_Feuerbach.md` | **148 l.** ; **22 citations collationnées mot à mot** (fiche **fusionnée** — voir ci-dessous) |
| Source primaire | édition française de **1864** (Paris, Librairie internationale, A. Lacroix, Verboeckhoven & Cie), traduite de l'allemand **par Joseph Roy, avec autorisation de l'auteur** ; numérisée par Wikisource (`Feuerbach - Essence du Christianisme, 1864.pdf`, 407 pages de scan), transcription **proofread de niveau 4** dans l'espace `Page:` |
| Pagination | relevée sur les **en-têtes de page** du même exemplaire : Préface p. I-XIX, Introduction p. 21-58, 1ʳᵉ partie p. 59-224, 2ᵉ partie p. 225-320, Notes p. 321-396 ; décalage constant `folio = scan − 11` |
| Structure | les 28 chapitres avec leurs cotes de page, relevés sur le sommaire et les ouvertures de chapitre |
| Maillage | 4 liens penseurs (Feuerbach, Marx, Engels, Hegel) **avec retours posés dans les 4 fiches** ; 6 concepts (`Aliénation`, `Conscience`, `Matière`, `Idée`, `Mystère`, `Histoire`) **avec retours posés** ; 4 disciplines ; 1 période ; 1 courant |
| Postérité | sourcée SEP : « Ludwig Feuerbach » (Todd Gooch, première publication 2013-12-09, révision substantive 2023-09-20) |

**Méthode à retenir — le scan paginé proofread.** Pour un ouvrage ancien, la source la plus fiable
n'est pas le texte brut mais les **pages `Page:`** d'une transcription proofread : chaque page y porte
son folio dans l'en-tête `{{nr|…}}`, et l'OCR y est relu par un humain. La reconstruction du livre
(407 pages) et l'extraction des folios se font par l'API MediaWiki (un lot de 25 pages par requête) ;
la double vérification des folios (recto `{{nr|N|tête}}` / verso `{{nr||tête|N}}`) est indispensable,
sinon la pagination est décalée d'une page sur les folios pairs.

**Trouvaille de session** : la Préface de la seconde édition, collatée p. XIV, porte « La religion est
le rêve de l'esprit humain » — l'exact pendant français de la citation allemande « Die Religion ist
der Traum des menschlichen Geistes » que la fiche de l'auteur donnait comme **attestée** dans la même
préface (1843). Les deux versions se vérifient donc l'une l'autre ; c'est un gain de collation, pas
une coïncidence.

**Divergence signalée** : l'édition française collationnée ajoute au texte allemand de 1841 la
**Préface de la seconde édition** (1843) et un appareil de **Notes** (p. 321-396) ; les cotes de page
sont donc celles de l'exemplaire français, non de l'original. Le **titre du ch. XIII est tronqué
dans l'imprimé** (« LE MYSTÈRE DE LA PREMIÈRE ») : il est cité tel quel, sans reconstitution.

**Fusion de deux sessions concurrentes.** Une autre session avait créé, en parallèle, sa propre
fiche du **même ouvrage**, collatée sur **la même source** (édition de 1864, offset
`folio = scan − 11`). Les deux versions ont été **fusionnées en une seule fiche à 22 citations**
(15 + 7 uniques) : la structure complète — y compris le ch. XIX, que seule la version du 15-11
listait — et la postérité sourcée SEP sont conservées, et la citation tronquée de la version du
14-11 a été rétablie dans sa forme exacte (« … ce qu'il y a de plus grand **et de plus sublime** »,
p. 86). Les **22 citations** ont été **revérifiées mot à mot** contre le corpus paginé après
fusion : **22/22 présentes une seule fois**. Deux d'entre elles chevauchent une charnière de page
(p. 29→30 et p. 59→60) — la seconde localisation est déjà signalée dans la fiche, la première a
été corrigée. Trois écarts typographiques résiduels ont été réparés (`l'on` → `l’on`,
`"objectivé"` → `“objectivé”`).

**Effet de bord traité** : le lien vers `E_Concepts/Idee/Idee` a porté le concept à **8 citations**,
donc sa cible de profondeur de 30 à 45 lignes ; la fiche n'en comptait que 35. Elle a été complétée
dans le même lot (35 → 57 l.) par un **cinquième sens de l'Idée** — l'« idée mystique de l'espèce »
de Feuerbach (p. 288) — et par une section « pièges de lecture ». C'est la troisième occurrence du
piège de profondeur (après `Isaac_Newton` et `Determinisme`).

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 423 fichiers / 7 688 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (700 l.) ; couverture œuvre ↔ penseur
**91/168 (54 %)**, 77 penseurs sans œuvre.

**Suite** : série S1, **4 œuvres restantes** — `Giordano_Bruno` (it), `Jean_Bodin` (fr),
`Schelling` (allemand), `Parmenide` (fragments grecs).

---

## 29. SESSION 2026-11-16 — création de la fiche d'œuvre *Dialoghi metafisici* (Giordano Bruno)

**Ce qui a été fait.** La série S1 s'est poursuivi par une œuvre : `D_Oeuvres/Giordano_Bruno/`
(**141 l.**), qui couvre les trois dialogues métaphysiques de Bruno — *La cena de le ceneri*,
*De la causa, principio e uno*, *De l'infinito, universo e mondi*, tous publiés **à Londres en
1584** (SEP ; IEP) et réunis dans le volume des *Dialoghi metafisici*.

**Source primaire.** Édition **Giovanni Gentile**, *Dialoghi metafisici*, *Opere italiane* I,
Bari, Gius. Laterza & Figli, **1925**, **2ᵉ édition revue et augmentée** (« nuovamente ristampati
con note ») — exemplaire Internet Archive `bruno-dialoghi-metafisici` (448 feuilles), retranscrit
sur Wikisource italien. **16 citations collationnées mot à mot**, chacune relue **sur l'image de
la page**, chacune vérifiée **présente une seule fois** dans l'ouvrage ; **une seule** chevauche
une charnière de page (p. 269→270).

**Méthode — la pagination quand le gabarit `{{nr}}` est absent.** Contrairement au cas
Feuerbach, les pages `Pagina:` de Bruno ne portent **aucun** gabarit de folio. La pagination
imprimée a été établie par **trois sources concordantes**, puis confirmée à l'image :
1. le `pagelist` de l'`Indice:` (`23=1`) ⇒ **page imprimée = scan − 22** ;
2. le `scandata.xml` d'Internet Archive ⇒ **420 pages numérotées sur 420 conformes** à cette loi
   (hors les trois premières feuilles de couverture) ;
3. le folio transcrit **en ligne isolée** en tête de page (233 pages sur 448 ; **toutes conformes**).
⚠️ **Les pages d'ouverture de dialogue ne portent pas de folio imprimé** (p. 247, p. 338) :
leur pagination repose donc sur (1) et (2), non sur une lecture directe.

**Piège majeur — la transcription n'est pas proofread.** Les pages `Pagina:` de Bruno sont de
**niveau 1** (non relues) et la collation a donc été faite **sur l'imprimé**, non sur la
transcription. Trois défauts ont été relevés et corrigés : « si » → « **sii** possibile » (p. 100) ;
virgule parasite après « conoscere nella » (p. 204) ; « **il** spacio immenso » → « **lo** spacio
immenso » (p. 338) — **ce dernier était déjà repris dans la fiche de l'auteur**, qui a été corrigée
le même jour. La transcription accentue en outre **systématiquement** « piú », « puó » là où
l'imprimé porte « più », « può » (grave, conforme à l'italien moderne).

**Divergence signalée.** L'édition collationnée est une **réédition de 1925** : elle ajoute les
notes de Gentile, la Préface de l'éditeur (p. V-XXIII) et l'Appendice (p. 419-426), absents des
éditions de 1584. Les cotes sont celles de l'exemplaire de 1925.

**Maillage.** Retour dans la fiche de l'auteur ; **6 concepts** enrichis (`Apeiron`,
`Moteur_immobile`, `Causalite`, `Les_quatre_causes`, `Matiere`, `Espace` — retours posés) ;
**2 disciplines** (Métaphysique, Ontologie) ; **2 courants** (Humanisme, Science) ; la période
(03_Renaissance).

**Effet de bord — trois faux positifs de couverture.** La fiche d'œuvre mentionne
**Nicolas de Cues, Marsile Ficin et Parménide** ; le garde-fou de bidirectionnalité a donc imposé
trois réciproques dans leurs fiches, ce qui les fait compter comme « ayant une œuvre liée ».
Or **aucun n'a d'œuvre propre dans le coffre** : le compteur passe à **95/168 (56 %)** alors que la
couverture réelle est **92/168 (55 %)**. C'est la **deuxième occurrence** du faux positif du sens
de lecture (après Hayek, compté par la fiche d'œuvre *First Principles*) — il est ici documenté
dans le README, le TODO et la fiche d'œuvre.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` **424 fichiers / 7 721
liens / 0 cassé / 0 fuite** ; `--bidirectional` **OK** ; `depth_metrics` **0** ; `citation_check`
**0/0** ; `artifact_check` **0** ; `build_index --check` à jour (**701 l.**) ; couverture œuvre ↔
penseur **95/168 (56 %)** dont 3 faux positifs ; **92** œuvres, **104** concepts.

**Suite** : série S1, **3 œuvres restantes** — `Jean_Bodin` (fr), `Schelling` (allemand),
`Parmenide` (fragments grecs).

## 30. SESSION 2026-11-24 — création de la fiche d'œuvre *Les Six Livres de la République* (Jean Bodin)

**Ce qui a été fait.** La série S1 s'est poursuivie par une œuvre : `D_Oeuvres/Jean_Bodin/`
(**161 l.**), *Les Six Livres de la République*, **1re édition française, Paris, Jacques du Puys,
1576**. Bodin est l'un des penseurs les plus cités de la file encore sans œuvre ; sa fiche ne
pointait que vers l'ouvrage, sans qu'aucune fiche d'œuvre n'existe.

**Source primaire.** Exemplaire numérisé par la **BnF (Gallica, ark `btv1b86268103`)**, réhôté par
Internet Archive (`LesSixLivresDeLaRpublique`) et Wikimedia Commons
(`Bodin - Les Six Livres de la République, 1576.djvu`, 131 Mo). **12 citations collationnées mot à
mot**, chacune relue **sur l'image de la page**, chaque folio lu sur l'image.

**Méthode — deux instruments, aucun fiable pour la collation.**
1. La transcription Wikisource (500 pages `Page:`) est de **niveau 1** (467 sur 500 non proofread) et
   **mêle une orthographe modernisée** : la Préface et le *Sommaire des chapitres* sont en français
   moderne, le corps du texte en orthographe de 1576. Elle a servi à **localiser** les passages,
   jamais à les collationner.
2. La **Table des matières** finale (f. 761-780, ~2 700 entrées paginées) est un excellent
   instrument de navigation — c'est par elle qu'ont été repérés les passages sur les p. 134, 198, 199,
   229, 253, 337 et 543.
3. La collation a donc été faite **sur l'image** (rendu `thumb.php` de Commons, 1 500 px), comme
   pour Bruno.

**Piège majeur — la pagination imprimée de l'exemplaire est discontinue.** La loi **page imprimée =
scan − 20** a été vérifiée sur 14 pages, mais **six pages portent un folio qui ne suit pas la suite** ;
deux cas ont été vérifiés sur l'image :
- le **scan 134** porte le folio « **115** » pour un texte que la *Table des matières* renvoie à la
  p. **134** (« parole du Prince doit estre comme vn oracle », « Loix pactiõnees ») ;
- les **scans 290-291** portent les folios « **258-259** », insérés entre les p. 268 (scan 288) et
  273 (scan 293) — les p. 269-272 ne figurent pas dans la séquence numérisée.
Le folio fautif est **imprimé tel quel** : ce n'est pas un artefact de transcription. **Règle** : lire
le folio sur l'image, ne jamais le déduire ; croiser avec l'index final, sans lui faire confiance
pour la pagination. Aucune des 12 citations retenues ne tombe sur une page atypique.

**Correction.** La fiche de l'auteur citait la définition de la souveraineté en **« livre I, ch. 1 »** :
elle est au **livre I, ch. IX, f. 125** dans l'édition de 1576 (le titre du chapitre est porté au
pied de la p. 124 : « DE LA SOUVERAINETE. CHAP. IX. »). Les éditions tardives la citent en « I, 8 »
(SEP, d'après McRae 1962) — le **numérotage des chapitres du livre I diffère d'une édition à l'autre**
(11 chapitres en 1576, 10 ensuite : le chapitre « Du Prince tributaire ou feudataire » n'y figure
plus). Référence corrigée dans les deux fiches.

**Structure.** 6 livres et 39 chapitres relevés sur le **Sommaire imprimé** ; les divisions de livres
sont données par les **titres courants** (au verso « DE LA REPVBLIQVE », au recto « LIVRE PREMIER. »,
« LIVRE SECOND. », « LIVRE TROISIESME. », « LIVRE QVATRIESME. », « LIVRE CINQVIESME. »,
« LIVRE SIXIESME. »). L'ouverture du livre II a été lue sur l'image (f. 221) ; les ouvertures des
livres III à VI sont déduites des titres courants et signalées comme telles.

**Maillage.** Retour dans la fiche de l'auteur ; **5 concepts** (`Souverainete`, `Justice`,
`Raison_dEtat`, `Liberte`, `Nature` — retours posés) ; **2 courants** (`Philosophie_Politique`,
`Humanisme`) ; **2 disciplines** (`Philosophie_Politique`, `Epistemologie`) ; la période
(03_Renaissance, table « Philosophie politique ») ; **4 réciprocités de penseurs** imposées par le
garde-fou de bidirectionnalité (Machiavel, Hobbes, Montesquieu, Rousseau — posées dans leurs
fiches). **Aucun faux positif de couverture** ajouté : ces quatre penseurs ont déjà une œuvre.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` **425 fichiers / 7 756 liens / 0 cassé / 0 fuite** ;
`--bidirectional` **OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `build_index --check` à jour (**702 l.**) ;
couverture œuvre ↔ penseur **96/168 (57 %)** — dont les **3 faux positifs** déjà connus (couverture réelle
**93/168 (55 %)**) ; **93** œuvres ; **104** concepts.

**Suite** : série S1, **2 œuvres restantes** — `Schelling` (allemand), `Parmenide` (fragments grecs),
à traiter par sources secondaires assumées. **Mises** reste absent du coffre.

## 31. INFRA — CI sur runner self-hosted (2026-11-24)

**Le symptôme.** Depuis le push du 2026-11-24, le job *Qualité du coffre* échoue en 1-7 s
avec l'annotation GitHub : « *The job was not started because recent account payments have
failed or your spending limit needs to be increased* ». Ce n'est **pas** un échec de contenu :
la porte passe au vert en local sur l'arbre exact poussé, et une relance du run échoue
identiquement. Le job ne démarre jamais.

**Le diagnostic.** Le coffre est un dépôt **privé** et la CI tournait sur `ubuntu-latest`, donc
sur des minutes GitHub-hosted — or le compte `soloofboom` est en difficulté de facturation. Deux
voies : corriger la facturation (hors de portée de l'agent), ou **sortir des minutes**.

**La contrainte à ne pas oublier.** Un runner self-hosted est rattaché à **un seul dépôt**. Les
runners déjà en service (Mac Studio ×6, Zotac ×2) sont enregistrés sur `soloofboom/rif` : ils
**ne peuvent pas** exécuter le job du coffre, quel que soit le `runs-on` écrit dans le workflow.
Il faut une instance dédiée au coffre — c'est la troisième occurrence du piège du « sens de
lecture » du graphe (cf. §18.5 et la session Bruno).

**La solution retenue.** Un runner dédié sur le **Zotac** (Ubuntu 24.04 x64, 4 cœurs, 302 Go
libres), choisi pour trois raisons : environnement **Linux**, identique à l'`ubuntu-latest` que le
workflow remplaçait (donc pas de dérive de comportement des garde-fous) ; machine **dédiée** et
toujours allumée, alors que les 6 runners du Mac Studio sont pris par les jobs RIF ; et charge
négligeable — la porte de qualité ne prend que **3 s** de Python pur.

- Runner : `zotac-philo-1`, étiquette `philo-ci`, service systemd
  `actions.runner.soloofboom-Philo.zotac-philo-1.service`, installé dans `~/actions-runner-philo`
  sur le Zotac. Les runners RIF (`actions.runner.soloofboom-rif.zotac-1/2`) sont **intacts**.
- Installation **reproductible** : `scripts/setup-ci-runner.sh` (nouveau), utilisable en une
  commande depuis le poste de travail (`./scripts/setup-ci-runner.sh --remote zotac`) ou
  directement sur la machine cible avec un `REG_TOKEN`.
- Workflow : `.github/workflows/quality.yml` passe de `runs-on: ubuntu-latest` à
  `runs-on: [self-hosted, philo-ci]`, avec `timeout-minutes: 15` — si le Zotac est éteint, le
  job est coupé au lieu de pendre en file d'attente.

**Ce que cela change pour levault.** La CI n'est plus dépendante des minutes GitHub : elle ne
tourne **que** si le Zotac est allumé et connecté. Le filet de sécurité immédiat reste la porte
**locale** (`scripts/quality_gate.py`, à lancer avant chaque push). La vérification **facture
périmée** reste à faire de côté : une fois le compte réglé, on peut revenir à `ubuntu-latest` ou
garder le self-hosted (plus robuste, gratuit).

**Résultat (vérifié le 2026-11-24)** : le push `d04d8cc` a déclenché le job, qui a **démarré**
(pour la première fois depuis le blocage) et s'est terminé **vert en 55 s**, avec
`Runner name: 'zotac-philo-1'` et `Current runner version: '2.338.2'`. La flotte RIF est intacte :
les 8 runners de `soloofboom/rif` sont toujours en ligne, et les deux runners Zotac de RIF sont
libres. **La voie self-hosted contourne donc bien le blocage de facturation** — la suspension du
compte ne gèle pas les dépôts privés pour les runners self-hosted.

**À faire une fois le compte réglé** : décider s'on garde le self-hosted (gratuit, mais dépendant
de l'allumage du Zotac) ou si on revient à `ubuntu-latest` (minutes, mais plus standard).
## 32. SESSION 2026-11-24 (docs) — `AGENTS.md` sous le budget d'injection : journal sorti vers `JOURNAL.md`

**Le constat.** `AGENTS.md` pesait **73 605 octets** alors que le budget d'injection du contexte
est de **65 536 octets** : **8 462 o (11,5 %) étaient tronqués à chaque tour**, en pleine archive
de septembre. La cause était cumulative : depuis le 2026-11-06, chaque session ajoutait son bloc
« ▶ Reprise » en tête du fichier — **13 blocs** et une archive périmée. Le fichier avait cessé
d'être ce qu'un `AGENTS.md` doit être (des règles stables) pour devenir un journal.

**Ce qui a été fait.** Séparation en deux fichiers, **sans perte de contenu** :
- `AGENTS.md` (**73 605 → 10 742 o**, 893 → 162 l.) ne garde que le **stable** : ce qu'est le dépôt,
  l'ordre de lecture, les commandes et la porte de qualité, les **8 règles**, les conventions de
  fiche et de commit, la cadence de batches, les **pièges connus** (une ligne chacun, détail
  renvoyé à `VERIFICATION.md`), et un **état actuel mesuré** avec la file immédiate.
- `JOURNAL.md` (nouveau, **65 455 o**, 789 l.) reprend **mot pour mot** les 13 blocs de reprise,
  l'archive du 28-10 et les quatre sections de septembre (743 lignes vérifiées présentes, 0
  manquante), avec un sommaire daté en tête et un avertissement : les chiffres y sont **datés**.
- Convention inscrite dans `AGENTS.md` : une session se consigne dans `PLAN.md` (§ daté),
  `TODO.md` (registre) et `JOURNAL.md` (récit, en tête) ; `AGENTS.md` ne s'édite que si une
  **règle**, une **convention** ou l'**état actuel** change.

**Vérifications.** Porte de qualité relancée : **PORTE OUVERTE** ; `verify_links` **424 fichiers /
7 725 liens / 0 cassé / 0 fuite** ; `--bidirectional` **OK** ; `depth_metrics` **0** ;
`citation_check` **0/0** ; `artifact_check` **0** ; `build_index --check` à jour (**701 l.**) ;
couverture **95/168 (56 %)**. Les scripts ne lisent que les racines du coffre + `INDEX.md` : ni
`AGENTS.md` ni `JOURNAL.md` n'entrent dans les garde-fous, l'`INDEX` reste inchangé. `README.md`
gagne les deux lignes manquantes de sa table « Reprendre le travail ».

**Reste ouvert (même défaut, non traité ici).** `TODO.md` (87 322 o) empile les mêmes blocs
« Dernière mise à jour » : il n'est **pas injecté**, donc non bloquant, mais la même cure
(registre court + historique vers `JOURNAL.md`) reste à faire quand on voudra l'alléger.

**Note de fusion (2026-11-24).** Cette session docs et la session Bodin (§30) ont travaillé
**en parallèle** le même jour ; en rebasant le commit docs sur `main`, sa section §30 est
**re-numérotée §32** pour ne pas entrer en collision avec le §30 de Bodin ni décaler le §31
(CI self-hosted). Numérotation définitive de la journée : **§30 Bodin, §31 CI, §32 docs**.
