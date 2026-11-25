# 15. SESSION P9→P21 — la file des concepts sous seuil est vidée (2026-10-20)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Départ :** la série P1→P8 (§13) avait ramené la file de 55 à 37 concepts sous le seuil. Les 37
restants — de `Theorie_des_Formes` (17 citations, 28 l.) à `Correspondance` (1 citation, 13 l.) —
ont été traités par lots successifs, du plus cité au moins cité, sur le même modèle qu'en P1→P8 :
un lot = un commit, aucune fiche créée, toute citation reprise du corpus ou signalée comme
paraphrase, toute réciproque posée dans le même commit.

| Lot | Fiches | Résultat |
|---|---|---|
| **P9** | `Theorie_des_Formes` · `Ignorance_socratique` · `Moteur_immobile` | **81** · **60** · **60 l.** — les trois objections du *Parménide*, la formule socratique et ses trois sens, les trois attributs du premier moteur |
| **P10** | `Scolastique` · `Intentionnalite` · `Nominalisme` | **61** · **65** · **64 l.** — la *quaestio* et ses quatre temps, le couple noèse/noème, l'argument occasionnel d'Ockham |
| **P11** | `Idee_innee` · `Obedissance_a_la_conscience` · `Les_quatre_causes` | **70** · **59** · **73 l.** — les trois versions de Descartes, l'épisode du *Criton*, les quatre questions d'Aristote |
| **P12** | `Anthropocene` · `Differend` · `Simulacre` | **49** · **37** · **52 l.** — le débat de datation, les genres de phrases, les quatre stades de l'image |
| **P13** | `Heteronormativite` · `Performativite` · `Modernite_liquide` | **38** · **41** · **37 l.** — la norme et non la nature, l'acte de langage performatif, les tests de la métaphore |
| **P14** | `Juste_milieu` · `Causalite` · `Symbole` | **63** · **68** · **64 l.** — le milieu « relatif à nous », les quatre questions de la causalité, la triade de Peirce |
| **P15** | `Communs` · `Idee` · `Matiere` | **48** · **34** · **38 l.** — bien public et bien commun, les quatre sens de l'Idée, le couple hylè/morphè |
| **P16** | `Simulacre` · `Anthropocene` · `Communs` | **52** · **49** · **48 l.** — ces trois concepts, cited ≥ 8 fois, repassaient sous le seuil de 45 l. : complétion en conséquence |
| **P17** | `Determinisme` · `Ethique` · `Memoire` | **35** · **36** · **36 l.** — le problème de la liberté, les trois questions de l'éthique, la mémoire comme orientation du temps |
| **P18** | `Espace` · `Refoulement` · `Savoir` | **37** · **36** · **44 l.** — les trois traditions de l'espace, les trois questions du refoulement, savoir et pouvoir |
| **P19** | `Mystere` · `Musique` · `Correspondance` | **33** · **36** · **30 l.** — les quatre sens du mystère, la musique comme cas philosophique, le système des correspondances |
| **P20** | `Zoon_politikon` · `Question_socratique` · `Socratisme` | **47** · **45** · **46 l.** — politès et logos, les trois formes de la question socratique, les petits socratiques |
| **P21** | `Inconscient` · `Forme` · `Libre_arbitre` · `Responsabilite` | **55** · **47** · **47** · **47 l.** — inconscient freudien et jungien, les quatre emplois de la forme, la compatibilité, les quatre formes de responsabilité |

### 15.1 Ce que la série a révélé

- **Le seuil est à deux vitesses** : 45 l. pour un concept cité ≥ 8 fois, 30 l. sinon. Ajouter un lien
  peut donc **faire remonter** une fiche de la catégorie basse à la catégorie haute : c'est arrivé à
  `Simulacre`, `Anthropocene` et `Communs` en P16, qui ont dû être complétés une seconde fois.
- **Les liens cassés se cachent dans les ajouts** : dix-sept ont été introduits puis corrigés dans
  la même série (noms de fichiers manquants comme `E_Concepts/Bien` ou `E_Concepts/Nature`,
  cibles inexistantes comme `C_Philosophes/Elinor_Ostrom`, auto-liens).
- **Les fiches sans contrepartie** : `Michael Warner`, `J. L. Austin`, `Elinor Ostrom` et `Hans Jonas`
  n'ont pas de fiche dans le corpus ; ils sont désormais laissés en prose plutôt que liés vers
  des fichiers absents.

### 15.2 Bilan

- **Métriques** : `verify_links.py --bidirectional` — **339 fichiers, 4675 liens, 0 cassé, 0 fuite `wiki/`** ;
  bidirectionnalité à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **TOTAL sous
  seuil : 0** : plus aucun penseur, aucune œuvre, aucun concept sous le seuil de profondeur.
- **Dette soldée** : la dette de profondeur du dépôt est **entièrement soldée** — 55 concepts sous
  seuil au début de la série P, 0 aujourd'hui.
- **Reste ouvert** : les seuils de profondeur ne sont plus une dette ; les pistes qui restent sont
  désormais **qualitatives** (A5 : liens concept→enseignement ; A6 : publication ; A7 : checklist
  de validation publique) et une relecture croisée des fiches de courant.

