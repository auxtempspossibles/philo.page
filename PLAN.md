# PLAN — file de travail

> **Comment lire le plan du coffre (depuis 2026-11-24, lecture par section).**
> - [`NOW.md`](./NOW.md) — l'**état mesuré du jour** : chiffres de la porte, file immédiate. **C'est ici qu'on reprend.**
> - `PLAN.md` (ce fichier) — la **file vivante** uniquement. Il ne contient plus de journal de session.
> - [`PLAN/roadmap/`](./PLAN/roadmap/README.md) — les **4 vrais plans produit & infra** (mise en ligne `philo.page`, curateur, MCP / harnais dialectique).
> - [`PLAN/`](./PLAN/README.md) — les **38 archives de sessions** (§0→§35, §37→§38), une par fichier, **inchangées**.
>   À lire **uniquement sur demande nominative** (« relis PLAN/18 »), jamais au démarrage.
> - [`JOURNAL.md`](./JOURNAL.md) — le récit des sessions, en tête = la plus récente.
> - [`TODO.md`](./TODO.md) — le registre d'avancement et son historique.
> - [`VERIFICATION.md`](./VERIFICATION.md) — sourcer, chercher, pièges connus.
>
> **Règle de rédaction (depuis 2026-11-24)** : une session ne crée **plus** une `## N.` dans ce
> fichier. Elle écrit `PLAN/NN_<sujet>.md`, met à jour **la file ci-dessous** et l'état mesuré
> dans `NOW.md`. Ce fichier ne doit **jamais** dépasser ~8 Ko : s'il grossit, c'est qu'un journal
> y est retombé.

## File courante — 2026-12-01 (mesuré : [NOW.md](./NOW.md))

### Fait le 2026-12-01 — `philo.page` : licence et CI sûre ([`PLAN/39_philo_page_licence_ci.md`](./PLAN/39_philo_page_licence_ci.md))

`bc22fc4` : `quality.yml` passe de `[self-hosted, philo-ci]` à **`ubuntu-latest`** — sur un dépôt
public, un job `pull_request` sur runner auto-hébergé laisserait exécuter du code arbitraire sur la
machine personnelle. Le commentaire qui justifiait le runner était **devenu faux** (`deploy-site`
tourne déjà sur `ubuntu-latest` avec succès). `LICENSE` ajouté : **CC BY-SA 4.0** pour les fiches,
**MIT** pour `scripts/` et `site/`. CI vérifiée verte sur `ubuntu-26.04` en 8 s.

**Reste à l'owner** : passer le dépôt en public, activer GitHub Pages, pointer le DNS OVH. Et
décider du sort de `notes/` et `strategie/` (8 fichiers suivis) qui deviendraient publics.

### Fait le 2026-12-01 — fiche d'œuvre Parménide, et S1 close ([`PLAN/38_oeuvre_Parmenide.md`](./PLAN/38_oeuvre_Parmenide.md))

`D_Oeuvres/Parmenide/Parmenide.md` (**80 l.**, commit `3414ca4`) — fragments DK 28 B 1-19, **5
citations collationnées** sur la traduction **Paul Tannery** (*Pour l'histoire de la science
hellène*, Alcan 1887, p. 243-246). **Le motif « secondaires assumées » est tombé**, comme pour
Schelling : le primaire est librement collationnable. Liens de retour dans Héraclite, Platon,
Aristote, Empédocle. Couverture **99/170 (58 %)** au maillage, **86/170 (50 %)** au sens strict —
Parménide passe de « mention » à « auteur déclaré ».

**Série S1 close : 12/12.** Berkeley, Galilée, Diogène, Saint-Simon, Taine, Spencer, James,
Feuerbach, Bruno, Bodin, Schelling, Parménide.

### Fait le 2026-12-01 — fiche Maslow ([`PLAN/37_fiche_Maslow.md`](./PLAN/37_fiche_Maslow.md))

`C_Philosophes/Maslow.md` (**99 l.**, commit `31f3262`) — premier psychologue humaniste du coffre,
maillage période XXe + `Authenticite` + `Eudaimonia`, `Inconscient` et le courant `Lacan`
**volontairement écartés** (contresens). Source de collation versionnée : le texte intégral de
« A Theory of Human Motivation » (1943), 27 pages, 3 citations verbatim aux p. 382, 370, 393.
La formule du marteau, absente du texte de 1943, **n'est pas citée**.
Maslow n'a pas d'œuvre : il entre au dénominateur du compteur (97/170 à ce moment-là ; 99/170
après Parménide).

### Creusements (§18.5.3, recoupé `git log -1` le 24-11)

- **Candidates réelles** : [`C_Philosophes/Malebranche.md`](./C_Philosophes/Malebranche.md)
  (86 l., git **09-13**) · [`C_Philosophes/Xenophon.md`](./C_Philosophes/Xenophon.md)
  (85 l., git **09-15**).
- **Faux positifs du filtre** : `Robert_Owen` (88 l., touché le **11-05**) et `Nicolas_de_Cues`
  (91 l., touché le **11-16**) — ne reprendre qu'avec une raison de fond.

### Trous et arbitrages ouverts

- `Mises` : toujours absent — trou structurel assumé de l'école autrichienne.
- *Manufacturing Consent* : texte non libre + débat Srebrenica/Rwanda que le coffre ne tranche pas.
- CI : le runner `zotac-philo-1` suppose le Zotac **allumé** ; la décision « self-hosted vs retour
  à `ubuntu-latest` quand le compte sera réglé » est notée dans [`PLAN/31_infra_CI_self_hosted.md`](./PLAN/31_infra_CI_self_hosted.md).
- ~~Cure `TODO.md`~~ **faite le 2026-12-01** : 112 582 → **33 770 o**, les 36 blocs historiques
  archivés dans `notes/TODO_historique_2026-12-01.md` (texte inchangé, vérifié ligne à ligne).
- **Dossier ouvert** (consigné dans la fiche d'œuvre) : aucune source consultée n'affirme que
  Schelling ait retiré ou fait réimprimer le *System* de 1800 — ne pas répéter cette affirmation.
- **Le compteur de couverture a deux sens** (mesuré 01-12, `scripts/coverage_authors.py`) :
  **99/170** liés par une fiche d'œuvre, **86/170** dont l'œuvre est **déclarée auteur** ; 12
  penseurs sont comptés sur simple **mention**. La porte n'affiche que le premier. **Arbitrage
  ouvert** : ajouter la ligne stricte à `quality_gate.py` (sortie `[INFO]`), ou la garder hors
  porte comme instrument de lecture ?
- **Deux fiches d'œuvre n'ont pas de ligne `Auteur :` normative** (`Principes_connaissance_humaine_
  Berkeley`, `Discorsi_Galilee`) — leur auteur n'est nommé que dans l'en-tête « la fiche de
  l'auteur vit dans ». Mineur, mais c'est ce qui rend le comptage strict dépendant d'un
  correctif dans `coverage_authors.py`.

## Sortie de lot (checklist, inchangée)

```bash
python3 scripts/quality_gate.py        # doit sortir OUVERTE avant le commit
python3 scripts/build_index.py         # si une fiche est créée
python3 scripts/coverage_authors.py    # si une œuvre est créée : le compteur strict bouge-t-il ?
# un lot = un commit ; hash reporté dans TODO.md ; file ci-dessus mise à jour ;
# récit en tête de JOURNAL.md ; état mesuré dans NOW.md.
```

## Feuilles de route (`PLAN/roadmap/`) & archives

- **Priorité immédiate (site live)** : [`PLAN/roadmap/01_mise_en_ligne_github_pages.md`](./PLAN/roadmap/01_mise_en_ligne_github_pages.md) (prolonge [`PLAN/34_site_philo_page.md`](./PLAN/34_site_philo_page.md)).
- **Plans futurs (rangés pour plus tard)** : curateur & fact-check [`PLAN/roadmap/02_harnais_curateur_contributions.md`](./PLAN/roadmap/02_harnais_curateur_contributions.md) · graphe LLM-ready, MCP & Harnais Dialectique [`PLAN/roadmap/03_graphe_mcp_harnais_dialectique.md`](./PLAN/roadmap/03_graphe_mcp_harnais_dialectique.md) · synthèse globale [`PLAN/roadmap/00_vision_open_core.md`](./PLAN/roadmap/00_vision_open_core.md).
- **Archives de sessions** : §0→§35, §37→§38 → [`PLAN/`](./PLAN/README.md) · section 0 (octobre, périmé) → [`PLAN/00_etat_octobre.md`](./PLAN/00_etat_octobre.md).
- Les blocs « ▶ Reprise » → [`JOURNAL.md`](./JOURNAL.md).
