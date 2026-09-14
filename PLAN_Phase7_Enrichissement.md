# PLAN — Phase 7 : Enrichissement et complétude

> **Objectif** : combler les derniers trous du projet — penseurs manquants, concepts 2ᵉ vague,
> œuvres 2ᵉ vague, penseurs XXIe, et homogénéisation.
> **Source** : [`TODO.md`](./TODO.md) (§ Phase 6 backlog) + [`wiki/liaison_plan.md`](./wiki/liaison_plan.md).
> **Date** : 2026-09-14

---

## 📍 État des lieux

| Zone | Statut | Manquant |
|---|---|---|
| `C_Philosophes/` | 89 fiches ✅ | 3 entités wiki sans fiche (Xénophon, Abélard, Antisthène) |
| `E_Concepts/` | 29 concepts ✅ | 7 concepts 2ᵉ vague |
| `D_Oeuvres/` | 6 œuvres ✅ | 8 œuvres 2ᵉ vague |
| `07_Contemporain/` | 5 penseurs ✅ | Morton, Bostrom, fiches IA |
| Renaissance | 6 penseurs ✅ | Valla |
| Toutes fiches | ✅ | Homogénéisation (40 vs 200 lignes) |

---

## 🔜 Ordre d'exécution recommandé

> **Principe** : créer d'abord les penseurs (ils alimentent concepts et œuvres),
> puis les concepts (ils alimentent les fiches penseurs), puis les œuvres.

### Étape 1 — 3 fiches penseurs manquantes (wiki)

Créer 3 fiches dans `C_Philosophes/` pour les entités du wiki sans fiche :

| # | Fiche | Période | Idées clés | Liens à poser |
|---|---|---|---|---|
| 1 | `Xenophon.md` | Antiquité | Mémoires, Cyropédie, Socrate historien | Socrate, Platon, Sparte, Anabase |
| 2 | `Abelard.md` | Moyen Âge | Logique, Théologie rationnelle, Dialectique | Anselme, Ockham, Scolastique, Argument ontologique |
| 3 | `Antisthene.md` | Antiquité | Cynisme, Apatheia, Contre les conventions | Socrate, Diogène, Cynisme (courant) |

**Règles** :
- Suivre `_TEMPLATE.md`
- Créer liens bidirectionnels vers `01_Antiquite/` et/ou `02_Moyen_Age/`
- Lier vers les concepts existants (Argument_ontologique, Maieutique, etc.)
- Vérifier avec `python3 scripts/verify_links.py`

### Étape 2 — 7 concepts 2ᵉ vague

Créer 7 fiches dans `E_Concepts/`, regroupées par famille :

| Famille | Concepts | Penseurs à lier |
|---|---|---|
| **Politique** | `Liberte`, `Justice`, `Bien` | Rousseau, Rawls, Aristote, Platon, Mill |
| **Épistémique** | `Connaissance`, `Verite`, `Raison` | Descartes, Kant, Hume, Wittgenstein, Hegel |

**Format** : suivre le modèle `E_Concepts/<Dossier>/<Dossier>.md` existant.
Chaque concept doit lier ≥ 2 penseurs + avoir les retours bidirectionnels.

### Étape 3 — 8 œuvres 2ᵉ vague

Créer 8 fiches dans `D_Oeuvres/`, dans l'ordre de valeur (penseurs les plus reliés en premier) :

| # | Œuvre | Auteur | Période | Pourquoi en premier ? |
|---|---|---|---|---|
| 1 | `Ethique_Nicomee_Aristote` | Aristote | Antiquité | 10 penseurs déjà fichés, pivot métaphysique |
| 2 | `Confessions_Augustin` | Augustin | Moyen Âge | 8 penseurs reliés, pivot patristique |
| 3 | `Summa_Theologiae_Thomas` | Thomas d'Aquin | Moyen Âge | 8 penseurs, somme scolastique |
| 4 | `Essai_connaissance_Hume` | Hume | Modernité | 7 penseurs, épistémologie fondatrice |
| 5 | `Critique_Jugement_Kant` | Kant | Modernité | 7 penseurs, troisième Critique |
| 6 | `Capital_Marx` | Marx | XIXe | 6 penseurs, œuvre fondatrice |
| 7 | `Etre_Temps_Heidegger` | Heidegger | XXe | 5 penseurs, œuvre majeure |
| 8 | `Structure_Revolutions_Kuhn` | Kuhn | XXe | 4 penseurs, philosophie des sciences |

**Règles** :
- Suivre `_TEMPLATE.md` de `D_Oeuvres/`
- Créer liens bidirectionnels (auteur + période)
- Vérifier avec `python3 scripts/verify_links.py --bidirectional D_Oeuvres`

### Étape 4 — Penseurs XXIe siècle

| # | Fiche | Domaine | Idées clés |
|---|---|---|---|
| 1 | `Timothy_Morton.md` | Écophilosophie / OOO | Hyperobjets, mélanconie écologique, interêtre |
| 2 | `Nick_Bostrom.md` | Transhumanisme | Risque existentiel, futur de l'humanité, substrat-indépendance |
| 3 | `IA_Transhumanisme.md` | Courant | Fusion homme-machine, singulitarité, posthumanisme |

### Étape 5 — Valla (Renaissance)

| Fiche | Idées clés | Liens |
|---|---|---|
| `Valla.md` | Humanisme, Philologie critique, Critique de la scolastique, Dialectique | Pétrarque, Érasme, Humanisme, Moyen_Age |

### Étape 6 — Homogénéisation

Parcourir les 89 fiches + 29 concepts + 14 œuvres et :
- Uniformiser la structure (intro + idées clés + biographie + influences + postérité + liens)
- Cible : 80-150 lignes par fiche (pas < 40, pas > 200)
- **À faire au fil de l'eau**, pas d'atelier dédié — à chaque retouche, vérifier la profondeur.

---

## 📏 Métriques de validation

Pour CHAQUE étape :

```bash
# 1. Liens : doit afficher « LIENS CASSÉS : AUCUN »
python3 scripts/verify_links.py

# 2. Bidirectionnalité (étapes 2 et 3 uniquement)
python3 scripts/verify_links.py --bidirectional E_Concepts
python3 scripts/verify_links.py --bidirectional D_Oeuvres

# 3. Pas de fuite LLM
grep -rn -iE "(The task is to|Let me |I should |Now the content)" E_Concepts/ D_Oeuvres/ C_Philosophes/ 2>/dev/null

# 4. Pas d'accents dans les noms de dossiers
ls E_Concepts/ D_Oeuvres/ | grep -E '[àâäéèêëîïôöùûüçœ]' 2>/dev/null
```

---

## 🧭 Conventions (rappel)

- **Fiches penseurs** : modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md)
- **Fiches concepts** : modèle existant `E_Concepts/<D>/<D>.md`
- **Fiches œuvres** : modèle [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md)
- **Nommage** : CamelCase / `_`, **pas d'accents** dans les noms de dossiers
- **Liens** : bidirectionnels pour les hubs (concepts, disciplines, périodes)
- **Un lien = bidirectionnel** — jamais un sens seul pour les hubs
- **Pas de fiches isolées** : chaque fiche créée lie vers l'existant et reçoit des retours
- **Committér après chaque étape** (`git add` puis `git commit`)

---

## ⏱️ Estimation

| Étape | Fiches à créer | Lignes de liens à ajouter |
|---|---|---|
| 1 — 3 penseurs | 3 | ~15 |
| 2 — 7 concepts | 7 | ~35 |
| 3 — 8 œuvres | 8 | ~30 |
| 4 — 3 penseurs XXIe | 3 | ~15 |
| 5 — Valla | 1 | ~10 |
| 6 — Homogénéisation | 110+ (revue) | 0 (ajustement) |

**Total** : ~22 nouvelles fiches + ~110 revues ≈ **Phase 7 complète d'ici 4-6 sessions**.

---

*Ce plan est à valider par l'utilisateur avant exécution. Adapter l'ordre si nécessaire.*
