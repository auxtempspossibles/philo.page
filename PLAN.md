# PLAN — Philo

> **Ce fichier = le plan d'exécution en cours.** `TODO.md` reste la source de vérité
> de l'avancement global ; `PLAN.md` dit **quoi faire maintenant**, dans quel ordre,
> avec les critères de sortie. Un agent qui arrive ici ne devrait avoir à rien deviner.
>
> Maj : **2026-10-05** · état vérifié sur le disque (`verify_links.py` : 220 fichiers, 2282 liens, 0 cassé, 0 fuite `wiki/`)

---

## 0. Où on est — en 6 lignes

- **96 fiches penseurs**, toutes ≥ 85 lignes. `E_Concepts/` 51 · `D_Oeuvres/` 14 · `B_Disciplines/` 9.
- Périodes `01`→`07` toutes remplies ; `01_Antiquite/periode.md` et les 3 courants neufs de `07` **commités** (B0 clos, `6242b6a`).
- **B1 clos** : B1.a commité (`31791cb`, 20 retours penseur→courant + Lyotard/Bauman ≥ 85 lignes) ;
  B1.b commité (`f3fa1db`, 6 retours discipline→penseur, dont Sartre→Phénoménologie apparu après le plan).
- Il reste **12 manquances préexistantes** (§2.c) : Kant ×7, Schopenhauer ×2 (05 + `E_Concepts/Progres`),
  Beauvoir, Thomas d'Aquin — à traiter en commit séparé ou backlog explicite. `Shankara→Plotin` = asymétrie **voulue**.
- Un **document de stratégie monétaire** (`strategie/roadmap-monetisation.html`) est écrit et chiffré, mais **dort dans un worktree non fusionné** (`.worktrees/feat-auto-20260930-b223ea72`).
- **Risque zéro côté git** : dépôt propre, tout est commité. Le blocage réel est l'**arbitrage §4**.

---

## 1. BLOCKER B0 — sécuriser avant tout (~10 min)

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

### B1.c — 12 manquances **préexistantes** (pas de la session du 30/09)

Trouvées en faisant un tour complet du graphe avec le script lui-même. À traiter **après** B1.a/b,
dans un commit séparé, ou à laisser explicitement en backlog — **mais pas de les ignorer en croyant
que le dépôt est à zéro** :

```
05_XIXe_Siecle/Existentialisme   -> Schopenhauer     06_Xxe_Siecle/Existentialisme -> Simone_de_Beauvoir
D_Oeuvres/Critique_Jugement_Kant -> Kant             E_Concepts/Das_absolute_Ich   -> Kant
E_Concepts/Eudaimonia            -> Kant             E_Concepts/Idealisme_subjectif -> Kant
E_Concepts/Idee_innee            -> Kant             E_Concepts/Tathandlung        -> Kant
E_Concepts/Theorie_des_Formes    -> Kant             E_Concepts/Scolastique        -> Thomas_d_Aquin
E_Concepts/Progres               -> Schopenhauer
```
(`A_Grege_Traditions/Indienne/Shankara.md -> Plotin` : penseur→penseur, **asymétrie voulue**, ne pas corriger.)

### Critère de sortie de B1

```bash
python3 scripts/verify_links.py                                  # LIENS CASSÉS : AUCUN ✓
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # OK ✓
python3 scripts/verify_links.py --bidirectional B_Disciplines     # OK ✓
git commit -am "B1: retours bidirectionnels courants XXIe + Ethique/Bioéthique"
```

---

## 3. PIÈGE N°1 DE LA SAISON — les deux conventions de liens

**C'est ce qui va faire perdre une heure à l'agent distrait.** Le dépôt a **deux** syntaxes,
et `verify_links.py` accepte les deux (il essaie « depuis la racine », puis « relatif au fichier »).
Donc **un lien écrit dans la mauvaise convention passe la vérification** tout en étant faux.

| Style | Syntaxe | Résout | Utilisé par |
|---|---|---|---|
| **racine** ✅ | `[[C_Philosophes/Kant\|Kant]]` · `[[E_Concepts/Liberte/Liberte\|Liberté]]` · `[[B_Disciplines/Ethique/Ethique\|Éthique]]` · `[[07_Contemporain/periode\|XXIe]]` | **OBS** (liens wikis natifs) | `_TEMPLATE.md`, TODO, la majorité du dépôt |
| **relatif** ⚠️ | `[[../../E_Concepts/Liberte/Liberte\|Liberté]]` | **pas** Obsidian depuis la racine ; résout seulement si `useMarkdownLinks` + résolution relative activée | toutes les fiches de **courant** de `06`/`07`, les `B_Disciplines/*/*.md` |

**Conséquence concrète** : les 3 nouvelles fiches de courant + `IA_Transhumanisme.md` + `B_Disciplines/Ethique/Ethique.md`
contiennent des liens `../../` que la vault **n'affichera probablement pas comme liens** dans le graphe
Obsidian, malgré `verify_links.py` vert. Le script ne peut pas détecter ça — il n'est pas Obsidian.

**Décision à prendre (une seule, courte)** :
- **(a) Unifier sur le style racine** — recommandé : c'est ce que fait `C_Philosophes/` partout et
  ce que le dépôt déclare comme convention dans `TODO.md` Phase 3. Coût : réécrire `../../X` → `X`
  dans ~30 fichiers, puis re-vérifier.
- **(b) Assumer le double style** et activer la résolution relative dans `.obsidian/` — mais
  `.obsidian/` est **gitignoré**, donc la config ne serait pas partagée. Faible.

➡️ **Ne pas faire ça en même temps que B1.** B1 d'abord (retours), unification ensuite, commit séparé.

---

## 4. ARBITRAGE À FAIRE PAR JEAN-CHRISTOPHE (pas par l'agent)

`strategie/roadmap-monetisation.html` (15 Ko, 30/09, dans le worktree `feat-auto-20260930-b223ea72`)
conclut : **geler l'enrichissement du corpus**. Verbatim :

> « Une 98ᵉ fiche n'a aucune valeur commerciale ici ; le premier euro, lui, en a une énorme. »

Sa thèse : **ne pas** se positionner sur la formation IA générique (228 organismes en France, marché
déclaré saturé) ni sur l'AI Act comme carnet de commandes (art. 4 n'exige **aucune** formation externe,
**aucun** certificat), mais sur la **gouvernance morale de l'IA** — qui décide, sur quelle base, qui en
répond — à 2 000–8 000 €/mission, où le corpus est le seul actif différenciant.

**Question à poser, une fois, au début de la session. Ne pas trancher à sa place.**

| Réponse | Ce qu'on fait |
|---|---|
| **OUI, on adopte** | (1) fusionner `strategie/` dans `main` ; (2) re-rubriquer `TODO.md` : le corpus passe en **« maintenance : mailonly, plus d'enrichissement »**, B0+B1 restent valides (ce sont des corrections, pas du contenu neuf) ; (3) le **livrable suivant n'est plus une fiche** mais **une page de vente « gouvernance morale de l'IA »**, appuyée sur des fiches existantes (Bostrom, Stiegler, Latour, Butler, Morton, Lyotard + `E_Concepts/Liberte`, `Intentionnalite`, `Moteur_immobile`) ; (4) puis 100 entreprises cibles → 10 RDV → **1 mission facturée** comme seuil avant tout autre investissement (pas de site, pas de logo, pas de Qualiopi avant). |
| **NON, corpus d'abord** | On descend au §5, par rendement décroissant. |

---

## 5. BACKLOG CORPUS — si la réponse est « corpus d'abord »

Par rendement, pas par ordre chronologique. Chaque lot = un commit, `verify_links.py` vert avant.

| | Lot | Contenu | Pourquoi ce rang |
|---|---|---|---|
| **K1** ★★★★★ | **Philo de la technique / IA** | Fiches penseurs : **Simondon**, **Bergson**, **Norbert Wiener**, **Huelseley** (Haraway en K3). Concepts : `Alignement`, `Pharmakon`, `Psychopouvoir`, `Surveillance`, `Milieu_associé` | C'est le **seul** lot qui sert les deux directions (corpus **et** avenue 1). Simondon/Bergson manquent aussi côté `05`/`06` → double valeur de liaison |
| **K2** ★★★★ | **Concepts des 3 courants neufs** | `Différend`, `Modernite_liquide`, `Communs`, `Hyperobjet`, `Anthropocene`, `Performativite`, `Intersectionnalite`, `Heteronormativite`, `Post_verite` | **Coût quasi nul** : ces termes sont **déjà nommés** dans les tableaux « Concepts clés » des fiches de courant, mais ne sont pas fichés. 9 fiches, 9 retours, et les courants cessent d'être des impasses |
| **K3** ★★★★ | **`F_Auteurs_Contemporains/`** (1 fiche : Stiegler) | **Haraway**, **Césaire**, **Mbembe**, **Said**, **Nussbaum**, **Sloterdijk** | Dossier le plus creux de l'arborescence `README` après les traditions. Haraway est à la charnière Genre + Écologie + Technique → la plus forte densité de liens |
| **K4** ★★★ | **`06_Xxe_Siecle/` profondeur** | Créer `Philosophie_du_Langage/` (Russell, Wittgenstein) et combler les 9 fichiers du dossier. `Axe2_Intro.md`/`plan.md` = notes de travail : **archiver** dans `notes/` ou supprimer | Le XXe est le siècle le plus pauvre en courants au regard des 40 fiches penseurs concernées |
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

**Worktree en suspens** : `.worktrees/feat-auto-20260930-b223ea72` — branche `feat/auto-20260930-b223ea72`,
base `a228682` (donc **antérieure** à `cc3b4fd`), contient **uniquement** `strategie/roadmap-monetisation.html`
en untracked. Fusion = `git checkout main && git add` de ce fichier depuis l'autre arbre, ou `cp` ;
pas de merge commit à proprement parler. À **gitignorer** dès que traité.

---

## 8. Prochain agent — commence ici

1. `cd ~/Philo && git log --oneline -3 && git status --short` — dépôt propre au 2026-10-05 ; B0 et B1 sont clos.
2. §2.c : trancher les **12 manquances préexistantes** (commit séparé) ou les assumer explicitement en backlog.
3. §4 : **pose la question de l'arbitrage**, n'y réponds pas toi-même. C'est LE blocage en cours.
4. §3 (unification du style de liens) et §5 (backlog K1…K6) uniquement sur réponse explicite.

**Cette section se périmera : tenir §0 et §8 à jour à chaque blockage clos.**
