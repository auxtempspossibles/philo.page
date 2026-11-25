# 2. BLOCKER B1 — refermer le maillage des courants neufs ✅ CLOS (2026-10-05)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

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

