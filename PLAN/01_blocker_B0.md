# 1. BLOCKER B0 — sécuriser avant tout ✅ CLOS (2026-10-03, `6242b6a` + `c314fdb` + `295c1ee`)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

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

