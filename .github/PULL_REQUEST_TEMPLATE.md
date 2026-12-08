## Résumé de la contribution

- **Type** : [ ] Nouvelle œuvre · [ ] Creusement penseur · [ ] Concept · [ ] Correction factuelle · [ ] Site `philo.page`
- **Auteur / Agent IA (si applicable)** : <!-- ex. humain, Claude, Gemini, GPT... -->
- **Fiche(s) touchée(s)** :

## Sources primaires & vérifiabilité

> Conformément à `AGENTS.md` et `VERIFICATION.md`, aucune fiche n'est acceptée sans sources vérifiables (`≥ 2` URLs HTTPS dont `≥ 1` source autoritaire ; Wikipedia seule refusée).

- **Édition(s) / URL(s) réellement consultée(s)** (Perseus, SEP, IEP, Internet Archive, Gallica, Wikisource proofread, Remacle, Britannica, Persée, Cairn…) :
  - 
  - 
- **Statut des citations ajoutées** : [ ] Collationnées (`.collation/SOURCES.json`) · [ ] Attestées (Stephanus/Bekker/§/p.) · [ ] Rapportées (`attribué`) · [ ] Aucune citation ajoutée

## Liste de contrôle avant fusion

- [ ] `python3 scripts/source_check.py <fiche>` vérifié pour les sources primaires (0 `MORT` / `FAUSSE`)
- [ ] `## Sources` suit le format canonique (`- **Type** — [Titre](URL) — note`)
- [ ] `python3 scripts/quality_gate.py` passe au vert (PORTE OUVERTE)
- [ ] `python3 scripts/quality_gate.py --changed --check-urls` passe au vert (schéma, sources, URLs, maillage, citations)
- [ ] Tous les liens internes utilisent `[[Dossier/Fiche|Libellé]]` avec la casse exacte
- [ ] Les retours bidirectionnels hub → penseur sont en place
- [ ] Le fichier `PLAN.md` n'est pas modifié dans cette PR
- [ ] `npm --prefix site run build` réussit sans erreur (si `site/` est modifié)
