# 7. Mémo technique

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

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

