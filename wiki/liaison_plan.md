# Plan de liaison — Karpathy Wiki → arborescence du projet

> **Objectif** : relier le wiki Karpathy (`wiki/`) à l'arborescence du projet
> (`E_Concepts/`, `C_Philosophes/`) **sans dupliquer le contenu**. Le wiki est un
> artefact *dérivé* des fiches `C_Philosophes/` (voir `wiki/log.md`) : il contient
> déjà le graphe de liens entités↔concepts. Ce plan l'utilise comme **plan de liaisons**.
>
> **Stat** : 2026-09-11 — conversion exécutée (famille B, A, C, D ; 25 fiches E_Concepts + 35 retours).

---

## 1. Ce que l'on a (recoupement)

| | Projet | Wiki Karpathy |
| --- | --- | --- |
| Penseurs | 83 fiches `C_Philosophes/` | 15 entités |
| Concepts | 4 (`Alienation`, `Dialectique`, `Histoire`, `Progres`) | ~27 concepts |

- **10 des 15 entités du wiki** correspondent à une fiche `C_Philosophes/` existante.
- **Aucun** des ~27 concepts du wiki n'est encore dans `E_Concepts/` → ~27 fiches à créer.
- 5 entités du wiki **n'ont pas de fiche** : Xénophon, Abélard, Antisthène, Sophistes, Mort de Socrate.

**Règle de nommage** (convention projet) : CamelCase, **pas d'accents**, `_` pour les noms composés.
Ex. `Maïeutique → Maieutique`, `Théorie des Formes → Theorie_des_Formes`, `Zoon politikon → Zoon_politikon`.

**Règle de liaison** : un lien = bidirectionnel. Fiche concept créée → lier vers la(les) fiche(s)
`C_Philosophes/` correspondante(s) → **ajouter le lien retour** dans la(les) fiche(s) de penseur.

---

## 2. Mapping concept → fiche `E_Concepts/` → penseurs à relier

Regroupé par famille. « Fiches » = fiches `C_Philosophes/` **existantes** à relier ;
« +créer » = entité sans fiche (à créer ou traiter en courant).

### A. Famille socratique (Grèce ancienne) → relier à **Socrate** (+ Platon si pertinent)

| Concept wiki | Fiche `E_Concepts/` proposée | Fiches `C_Philosophes/` à relier |
| --- | --- | --- |
| Maïeutique | `Maieutique` | Socrate; **+ Platon, Xénophon, Sophistes, Antisthène** |
| Ignorance socratique | `Ignorance_socratique` | Socrate |
| Intellectualisme moral | `Intellectualisme_moral` | Socrate |
| Examen de vie | `Examen_de_vie` | Socrate |
| Question socratique | `Question_socratique` | Socrate |
| Obéissance à la conscience | `Obedissance_a_la_conscience` | Socrate |
| Socratisme | `Socratisme` | Socrate (+ courants : cynisme, cyrénaïques, stoïcisme) |

**Fiches à créer** (entité sans fiche) : `Xénophon`, `Abélard`, `Antisthène`.
`Sophistes` = courant → plutôt une fiche courant (ex. `03_`/`01_` ou `B_Disciplines`) qu'une fiche penseur.
`Mort de Socrate` = événement → ne pas créer une fiche penseur.

### B. Famille aristoticienne → relier à **Aristote** (+ Platon, Kant)

| Concept wiki | Fiche `E_Concepts/` proposée | Fiches `C_Philosophes/` à relier |
| --- | --- | --- |
| Eudaimonia | `Eudaimonia` | Aristote; **+ Platon, Kant** |
| Juste milieu | `Juste_milieu` | Aristote |
| Les quatre causes | `Les_quatre_causes` | Aristote (+ Galilée/Newton → *sciences*, voir note) |
| Moteur immobile | `Moteur_immobile` | Aristote |
| Substance (ousia) | `Substance_ousia` | Aristote |
| Théorie des Formes | `Theorie_des_Formes` | Platon; **+ Aristote, Kant** |
| Téléologie | `Teleologie` | Aristote (+ Galilée/Newton → *sciences*) |

> Note « quatre causes / téléologie » : Galilée et Newton y apparaissent (aspect sciences).
> Privilégier le lien vers **Aristote** ; renvoyer science/moderne via `04_Modernite` ou `D_Oeuvres`, pas `C_Philosophes`.

### C. Famille médiévale → relier à **Anselme**, **Guillaume_d_Ockham**, **Thomas_d_Aquin**, **Augustin_d_Hippone**

| Concept wiki | Fiche `E_Concepts/` proposée | Fiches `C_Philosophes/` à relier |
| --- | --- | --- |
| Argument ontologique | `Argument_ontologique` | Anselme_de_Cantorbery, Guillaume_d_Ockham; **+ Abélard (à créer)** |
| Fides quaerens intellectum | `Fides_quaerens_intellectum` | Anselme_de_Cantorbery |
| Satisfaction vicaire | `Satisfaction_vicaire` | Anselme_de_Cantorbery |
| Nominalisme | `Nominalisme` | Guillaume_d_Ockham |
| Réalisme des universaux | `Realisme_des_universaux` | Anselme_de_Cantorbery |
| Scolastique | `Scolastique` | Anselme_de_Cantorbery, Thomas_d_Aquin |
| Augustinisme | `Augustinisme` | Augustin_d_Hippone |

### D. Famille allemande moderne → relier à **Fichte** (+ **Kant**, **Descartes**)

| Concept wiki | Fiche `E_Concepts/` proposée | Fiches `C_Philosophes/` à relier |
| --- | --- | --- |
| Das absolute Ich | `Das_absolute_Ich` | Fichte, Kant |
| Idéalisme subjectif | `Idealisme_subjectif` | Fichte, Kant |
| Tathandlung | `Tathandlung` | Fichte, Kant |

---

## 3. Ordre d'exécution recommandé

Par valeur (nombre de penseurs reliés) :

1. **Famille aristoticienne** (7 concepts × Aristote/Platon/Kant) — plus gros retour.
2. **Famille socratique** (7 concepts × Socrate) — fort, et lie aussi Platon/Xénophon.
3. **Famille médiévale** (7 concepts × Anselme/Ockham/Thomas/Augustin).
4. **Famille allemande** (3 concepts × Fichte/Kant).

Chaque fiche `E_Concepts/` créée doit :

- respecter `_TEMPLATE.md` (si E_Concepts en a un — cf. README) ;
- comporter **au moins 2 liens bidirectionnels** (concept → penseur + penseur → concept).

---

## 4. Décision à tracer (TODO Phase 5)

Deux options, **un choix à faire** :

- **(a) Convertir** : transformer les ~27 concepts du wiki en fiches `E_Concepts/` (ce plan). Le wiki devient alors *liée* à l'arborescence. Recommandé (contenu réel, déjà relié).
- **(b) Archiver** : laisser `wiki/` tel quel et ne pas l'intégrer.

→ **Recommandation : (a)**. Raison : le wiki est dérivé des fiches projet et contient ~23 concepts absents d`E_Concepts/`.
