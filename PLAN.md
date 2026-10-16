# PLAN — Philo

> **Ce fichier = le plan d'exécution en cours.** `TODO.md` reste la source de vérité
> de l'avancement global ; `PLAN.md` dit **quoi faire maintenant**, dans quel ordre,
> avec les critères de sortie. Un agent qui arrive ici ne devrait avoir à rien deviner.
>
> Maj : **2026-10-16** · état vérifié sur le disque (`verify_links.py` : 332 fichiers, 4023 liens, 0 cassé, 0 fuite `wiki/` ; bidirectionnalité verte sur `C_Philosophes`, `E_Concepts`, `D_Oeuvres`, `B_Disciplines` et `A_Grege_Traditions` — seule `Shankara→Plotin` reste asymétrique, **voulue**)

---

## 0. Où on est — en 6 lignes

- **136 fiches penseurs** (42 ≥ 85 l. comblées le 2026-10-08). `E_Concepts/` **98** (déchirée du lot
  enrichi + Mystère, Symbole, Rêve fusionné dans `Reve`) · `D_Oeuvres/` **26** ·
  `B_Disciplines/` 10 (`Litterature` ajouté, sans accent) · `F_Auteurs_Contemporains/` **7** ·
  traditions : **toutes** ont leur `periode.md` (Japonaise, Moyen_Orientale, **Chinoise et Indienne le 2026-10-16**).
  Verify : 332 fichiers, 4023 liens, 0 cassé, 0 fuite. Bidirectionnalité : **z dette**
  (58 retours concept→penseur posés le 2026-10-16 ; hors `Shankara→Plotin`, voulue).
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

> ⚠️ **Ne pas commit `.worktrees/`** — il n'est dans `.gitignore` **nulle part**.
> Ajouter une ligne `.worktrees/` au `.gitignore` en même temps que B0.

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
   Idées de suites possibles (aucune engagée) : fiches manquantes de second rang
   (Damiron, Paul Janet, Zhuangzi, Nagarjuna…), seconde passe de profondeur sur les œuvres
   encore < 60 l., relecture croisée des fiches de courant.
   **Pas de batch de subagents sans accord explicite.**
3. Avant de créer une fiche : `ls C_Philosophes/ E_Concepts/ D_Oeuvres/` — ne jamais lier un nom non listé (`Ficher d'abord, lier ensuite`, §5).
4. Tenir §0 à jour ; `verify_links.py` vert + `--bidirectional` sur le(s) dossier(s) touché(s) avant chaque commit (les 5 zones principales sont actuellement à 0 manquance, hors `Shankara→Plotin`, voulue).

**Cette section se périmera : tenir §0 et §8 à jour à chaque blockage clos.**
