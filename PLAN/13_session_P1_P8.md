# 13. SESSION P1→P8 — concepts sous seuil, par lots (2026-10-20)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Départ :** la session N1→N3 laissait **55 concepts sous le seuil** (45 l. si cités ≥ 8 fois, 30 l.
sinon). L'ordre de PLAN §11.1 s'applique — les plus cités d'abord : `Moteur_immobile` 20/45,
`Maieutique` 21/45, `Intellectualisme_moral` 20/45, `Examen_de_vie` 20/45.

**Règles de la série :** un lot = un commit · trois fiches par lot · aucune création de fiche ni
d'œuvre, seulement de la profondeur là où le graphe cite déjà · toute citation reprise du corpus
(donc déjà vérifiée) ou signalée comme paraphrase · toute réciproque posée dans le **même** commit ·
`verify_links.py --bidirectional` vert avant chaque commit.

| Lot | Fiches | Avant → après | Point du travail |
|---|---|---|---|
| **P1** | `Angoissee` | 26 → **75** | la catégorie jumelle de la grille N1 : le mot et ses voisins (*Furcht* / *Angst* / *Unruhe*), les trois figures, les trois dérives, les limites |
| **P2** | `Conscience` · `Temps` | 39 → **66** · 35 → **57** | les deux sens de « conscience » et l'intersubjectivité ; la temporalité comme projet ; l'instant kierkegaardien |
| **P3** | `Mort` · `Examen_de_vie` | 20 → **55** · 20 → **56** | la mort comme limite et comme apportion ; l'examen socratique et stoïcien |
| **P4** | `Beaute_Esthetique` · `Dignite_Homme` · `Scepticisme` | 28 → **54** · 25 → **53** · 25 → **67** | le jugement de goût ; les trois formulations de la dignité ; les tropes de Sextus |
| **P5** | `Observation` · `Realisme_des_universaux` · `Augustinisme` | 26 → **51** · 26 → **56** · 26 → **55** | les trois régimes d'observation ; les trois questions sur l'universal ; le noyau doctrinal augustinien |
| **P6** | `Argument_ontologique` · `Post-verite` · *Critique de la faculté de juger* (œuvre) | 25 → **56** · 23 → **48** · 58 → **71** | la structure de l'argument et sa critique kantienne ; la post-vérité ; l'œuvre repassait sous son seuil |
| **P7** | `Maieutique` · `Utopie` · `Metarecit` | 21 → **56** · 25 → **55** · 25 → **47** | l'*elenchos* en cinq moments ; la forme dialoguée de l'utopie ; le différend contre le métarécit |
| **P8** | `Tolerance` · `Intellectualisme_moral` · `Fides_quaerens_intellectum` | 25 → **59** · 20 → **47** · 26 → **63** | ce que la tolérance n'est pas ; l'objection d'Aristote à Socrate ; *credo ut intelligam* |

### 13.1 Effets de bord corrigés au passage

- `D_Oeuvres/Critique_Jugement_Kant` repassait sous le seuil de 70 l. : une œuvre citée ≥ 3 fois relève du
  seuil de 70, et non de 55 — le lien ajouté en P4 depuis `Beaute_Esthetique` l'avait fait basculer.
- Trois Anglicismes de cette œuvre corrigés au passage : « pleasure », « however », « l'respect ».
- Liens cassés détectés en cours de route et corrigés : `E_Concepts/Bien` (nom de fichier manquant),
  `E_Concepts/Liberte_arbitre` → `E_Concepts/Libre_arbitre/Libre_arbitre`, `E_Concepts/Fides_quaerens_intellectum`
  (nom de fichier manquant), `E_Concepts/Epoque/Epoque` → `E_Concepts/Epoche/Epoque` ; auto-lien supprimé dans
  `Beaute_Esthetique` et `Argument_ontologique`.

### 13.2 Bilan

- **Métriques** : `verify_links.py --bidirectional` — **339 fichiers, 4530 liens, 0 cassé, 0 fuite `wiki/`** ;
  bidirectionnalité à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **0 penseur, 0 œuvre sous
  seuil**, **37 concepts** (55 avant la série : **18 concepts sortis du seuil**).
- **Dette soldée** : 18 concepts remis au niveau de profondeur, 1 œuvre complétée, 1 bascule de seuil
  détectée et réparée.
- **Reste ouvert** : **37 concepts** sous seuil — les plus cités : `Theorie_des_Formes` 28/45,
  `Ignorance_socratique` 20/45, `Moteur_immobile` 20/45, `Scolastique` 27/45, `Intentionnalite` 26/45,
  `Nominalisme` 26/45, `Idee_innee` 25/45, `Obedissance_a_la_conscience` 20/45, `Les_quatre_causes` 26/45,
  `Juste_milieu` 24/45, `Causalite` 20/45, `Symbole` 18/45, `Zoon_politikon` 23/45, `Inconscient` 32/45 —
  puis 23 concepts à 30 l. (`Anthropocene`, `Differend`, `Simulacre`, `Determinisme`, `Ethique`, `Forme`…).

