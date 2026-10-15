# GOAL — Terminer le backlog Philo (K6 + K5)

> **Date :** 2026-10-13
> **State :** En cours
> **Source de vérité :** [TODO.md](./TODO.md) · [PLAN.md](./PLAN.md)

---

## 🎯 Objectif

**Compléter les deux derniers lots du backlog corpus : K6 (`D_Oeuvres/`) et K5 (traditions non-occidentales).**

À l'issue, le graphe sera à z dette (hors `Shankara→Plotin`, asymétrie voulue), tous les dossiers remplis, et la base de connaissances philo structurée et liée sera complète selon le plan initial.

---

## 📋 Tâches restantes

### K6 — `D_Oeuvres/` (21 → ~25 œuvres)

| Œuvre | Auteur | Prérequis |
|---|---|---|
| `Second_Sexe_Beauvoir` | Simone de Beauvoir | ✅ fiche penseur existante |
| `Etre_et_Neant_Sartre` | Jean-Paul Sartre | ✅ fiche penseur existante |
| `La_Societe_du_spectacle_Debord` | Guy Debord | ⚠️ fiche penseur à créer |
| `Technique_et_temps_Simondon` | Gilbert Simondon | ✅ fiche penseur existante |
| `Capital_Livre_I_Marx` | Karl Marx | ✅ fiche penseur existante |
| `L_Avenir_d_une_illusion_Freud` | Sigmund Freud | ⚠️ **fiche penseur à créer d'abord** |

**Règle :** suivre strictement [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE). Chaque fiche + retour bidirectionnel `**Œuvre** →` dans la fiche penseur.

### K5 — Traditions non-occidentales

| Tradition | À créer |
|---|---|
| `Japonaise/` | `periode.md` + fiches Watsuji, Dōgen |
| `Hébraïque/` | `periode.md` + fiches Buber, Levinas |
| `Islamique/` | `periode.md` (distincte de `Moyen_Orientale/`) |
| Préscolombienne | fiche de tradition |

**Note :** `Chinoise/` et `Indienne/` ont déjà leurs fiches penseurs mais manquent de `periode.md`.

---

## 🛠 Règles transversales (rappel dur)

1. **Ficher d'abord, lier ensuite** — ne jamais lier un nom non listé par `ls`.
2. **Un lien = réciproque** pour les hubs (concepts, disciplines, périodes, courants).
3. **Zéro création de fiche isolée** — poser les retours dans le même commit.
4. **Profondeur plancher : 85 lignes.**
5. **`verify_links.py` vert avant chaque commit.**
6. **Pas de batch de subagents sans accord explicite.**

---

## 📊 État actuel (2026-10-13)

- **271 fichiers** · **3387 liens** · **0 lien cassé** · **0 fuite `wiki/`**
- **Bidirectionnalité :** z dette (hors `Shankara→Plotin`, voulu)
- **Fiches penseurs :** 113 (42 ≥ 85 l.)
- **Concepts :** 74
- **Œuvres :** 21
- **Disciplines :** 9
- **Traditions :** Africaine ✅, Moyen_Orientale ✅, Chinoise ✅ (sans periode.md), Indienne ✅ (sans periode.md)

---

## 🔜 Ordre d'exécution recommandé

1. **K6 d'abord** — les œuvres sont le plus direct : suivre le template, créer chaque fiche avec son retour.
2. **K5 ensuite** — traditions non-occidentales, plus large mais structurellement similaire.

**Chaque lot = un commit.** Vérification `verify_links.py` avant chaque push.