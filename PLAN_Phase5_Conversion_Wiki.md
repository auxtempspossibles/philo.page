# PLAN — Phase 5 : convertir le wiki en fiches `E_Concepts/`

> **Plan d'exécution pas à pas, écrit pour être suivi mécaniquement.**
> Auteur : 2026-09-10 (suite du nettoyage wiki, commits `adc1036` + `7b8dbf8`).
> Source du contenu : [`wiki/liaison_plan.md`](./wiki/liaison_plan.md) (brouillon validé) et
> [`wiki/schema/config.md`](./wiki/schema/config.md).
> Exécutant visé : un modèle d'exécution qui suit des instructions sans improviser.

---

## ÉTAPE 0 — Porte de décision (OBLIGATOIRE avant toute écriture)

Le sort du wiki n'est **pas encore tranché**. Avant de commencer :

1. Demander à l'utilisateur de choisir, et attendre la réponse :
   - **(a) Convertir** — suivre ce plan en entier (recommandé, cf. `wiki/liaison_plan.md` §4).
   - **(b) Archiver** — suivre la section **BRANCHE (b)** en fin de plan et s'arrêter là.
2. Ne choisir soi-même ni (a) ni (b). Si l'utilisateur ne répond pas, STOP : signaler et s'arrêter.

---

## ÉTAPE 1 — Préconditions (à vérifier AVANT de commencer)

Exécuter et vérifier chaque commande. Si un contrôle échoue → STOP, signaler, ne rien modifier.

```bash
git status --short        # doit être vide (ou seulement .zcode/, qui ne se touche JAMAIS)
ls E_Concepts/            # doit montrer exactement : Alienation Dialectique Histoire Progres
ls 04_Modernite/periode.md   # doit exister
```

Ensuite lire ces 3 fichiers de référence (une seule fois, pour imprimer le format) :

1. `E_Concepts/Dialectique/Dialectique.md` — modèle de fiche concept.
2. `C_Philosophes/Karl_Marx.md` — modèle des liens retours.
3. `wiki/concepts/eudaimonia.md` — source de contenu.

---

## ÉTAPE 2 — Les 7 règles d'or (s'appliquent à TOUTES les étapes)

1. **Un lien = bidirectionnel.** Si la fiche concept A lie le penseur P, alors la fiche de P
   obtient la ligne retour vers le concept. Jamais un sens seul.
2. **Nommage sans accents**, CamelCase, `_` pour les noms composés (`Teleologie`,
   `Theorie_des_Formes`, `Obedissance_a_la_conscience`). Les dossiers ET les fichiers portent
   exactement le nom du tableau de l'ÉTAPE 4.
3. **N'écrire JAMAIS de raisonnement dans un fichier.** Le dépôt a déjà souffert de fuites LLM
   ("The task is to...", "Let me...", blocs d'analyse) qu'il a fallu nettoyer. On n'écrit dans
   les fichiers que le contenu final, en français. Réfléchir hors fichier.
4. **Ne rien modifier sous `wiki/`.** Le wiki reste tel quel ; la conversion ne crée des fiches
   que dans `E_Concepts/` et ajoute des lignes dans `C_Philosophes/`. Ne pas supprimer, ne pas
   renommer, ne pas lier `wiki/` depuis l'arborescence du projet.
5. **Différence de syntaxe des liens** (ne pas se tromper) :
   - dans les fiches `E_Concepts/` : `[[chemin\|Nom]]` (pipe **échappé** avec un `\`),
   - dans les fiches `C_Philosophes/` : `[[chemin|Nom]]` (pipe **normal**).
   Copier exactement ces formats.
6. **Labels = noms de dossiers sans accents.** Dans les lignes de retour de `C_Philosophes/`,
   le texte gras et le nom d'affichage sont le nom du dossier, ex. `**Teleologie**`, jamais
   `**Téléologie**`. Dans les fiches `E_Concepts/`, les liens vers les penseurs affichent le nom
   du fichier fiche (`Anselme_de_Cantorbery`), pas le nom francisé.
7. **En cas d'imprévu** (fiche absente, section absente, contenu source corrompu, doute) :
   STOP immédiat, ne rien improviser, signaler et attendre. Après 2 échecs de correction sur le
   même point → STOP.

---

## ÉTAPE 3 — Les deux formats à recopier exactement

### 3.1 Fiche concept à créer : `E_Concepts/<Dossier>/<Dossier>.md`

```markdown
# <Nom français du concept> (concept)

> **Note de concept** — <résumé en UNE ligne>.
> Les fiches des penseurs vivent dans [`../../C_Philosophes/`](../../C_Philosophes/),
> les synthèses de périodes dans `01`→`07` : pas de duplication, seulement des liens.

## Le concept

<2 à 5 lignes : définition + 2-3 caractéristiques clés, en français, rédigées à partir de la
fiche wiki source (sections Définition + Caractéristiques). Noms des penseurs en texte simple,
SANS liens dans cette section. Pas de balises [[entities/...]] du wiki ici.>

## Figures

- [[C_Philosophes/<FichePenseur>\|<FichePenseur>]] : <rôle en 1 ligne, tiré de la fiche wiki>. <(une ligne par penseur de la colonne « Penseurs à lier », dans l'ordre de la table)>

## Voir aussi

- Concepts : <TOUS les autres dossiers de la même famille, séparés par « · », au format [[../Dossier/Dossier\|Dossier]]>
<Pour Les_quatre_causes et Teleologie uniquement, ajouter en plus :>
- Périodes : [[../../04_Modernite/periode\|Modernité]] (Galilée et Newton : le finalisme écarté de la physique moderne)

---
*Créée le : <date du jour d'exécution, format AAAA-MM-JJ>*
```

Règles de la fiche :
- « Le concept » et la ligne « Note de concept » : rédiger à partir de la fiche wiki source
  (chemin dans la colonne « Source wiki » de l'ÉTAPE 4). Reprendre les faits, reformuler en
  français compact. **Ne pas inventer** de contenu absent de la fiche wiki ou des fiches penseurs.
- La section `## Figures` peut n'avoir qu'UN lien (concepts mono-penseur) : c'est normal, ne pas
  en ajouter d'inventés. La règle « ≥ 2 liens sortants » est satisfaite par la section
  `Voir aussi` (les confrères).
- Chaque fiche concept contient TOUJOURS au moins un lien penseur ET les liens confrères.

### EXEMPLE COMPLET — `E_Concepts/Eudaimonia/Eudaimonia.md` (famille B, à créer telle quelle)

```markdown
# Eudaimonia (concept)

> **Note de concept** — le bonheur/floraison comme but ultime de la vie humaine chez Aristote.
> Les fiches des penseurs vivent dans [`../../C_Philosophes/`](../../C_Philosophes/),
> les synthèses de périodes dans `01`→`07` : pas de duplication, seulement des liens.

## Le concept

L'*eudaimonia* (εὐδαιμονία), souvent traduite par « bonheur » ou « floraison », désigne chez
Aristote le but ultime (*telos*) de la vie humaine : non un état passif de plaisir, mais une
activité conforme à ce qui distingue l'être humain — l'exercice de la raison. Elle s'atteint par
la pratique de la vertu, conçue comme juste milieu entre deux excès, et s'inscrit dans la
téléologie aristotélicienne.

## Figures

- [[C_Philosophes/Aristote\|Aristote]] : le but final de la vie est l'*eudaimonia*, atteint par l'exercice de la raison (*Éthique à Nicomaque*, ~340 av. J.-C.) ; « le bonheur dépend de nous-mêmes ».
- [[C_Philosophes/Platon\|Platon]] : contrepoint — l'eudaimonia aristotélicienne se démarque de la théorie platonicienne des Formes.
- [[C_Philosophes/Kant\|Kant]] : contradicteur moderne — sa morale déontologique (devoir) rejette l'eudémonisme comme fondement de la morale.

## Voir aussi

- Concepts : [[../Juste_milieu/Juste_milieu\|Juste_milieu]] · [[../Les_quatre_causes/Les_quatre_causes\|Les_quatre_causes]] · [[../Moteur_immobile/Moteur_immobile\|Moteur_immobile]] · [[../Substance_ousia/Substance_ousia\|Substance_ousia]] · [[../Theorie_des_Formes/Theorie_des_Formes\|Theorie_des_Formes]] · [[../Teleologie/Teleologie\|Teleologie]] · [[../Zoon_politikon/Zoon_politikon\|Zoon_politikon]]

---
*Créée le : <date>*
```

### 3.2 Ligne retour à ajouter dans la fiche penseur : `C_Philosophes/<Penseur>.md`

- Section d'accueil : `## Liens avec d'autres philosophes` (vérifiée présente dans les 10 fiches
  cibles). Insérer les lignes **à la fin de cette section**, avant le titre `##` suivant.
- Format EXACT (pipe non échappé, point final) :

```markdown
- **<Dossier>** → [[E_Concepts/<Dossier>/<Dossier>|<Dossier>]].
```

- Une ligne par concept, dans l'ordre de la table de l'ÉTAPE 4. Ne pas réordonner les lignes
  existantes, ne rien supprimer.

---

## ÉTAPE 4 — Table de production (les 25 fiches, rien d'autre)

Ordre d'exécution des familles : **B → A → C → D** (valeur décroissante, cf. `wiki/liaison_plan.md` §3).
« Confrères » = TOUS les autres dossiers de la même famille (liens mutuels dans `Voir aussi`).

| # | Famille | Dossier + fiche à créer | Source wiki (`wiki/concepts/<slug>.md`) | Penseurs à lier |
|---|---------|--------------------------|------------------------------------------|------------------|
| 8  | B aristotélicienne | `Eudaimonia` | `eudaimonia` | Aristote, Platon, Kant |
| 9  | B | `Juste_milieu` | `juste-milieu` | Aristote |
| 10 | B | `Les_quatre_causes` | `les-quatre-causes` | Aristote (+ ligne Périodes) |
| 11 | B | `Moteur_immobile` | `moteur-immobile` | Aristote |
| 12 | B | `Substance_ousia` | `substance-ousia` | Aristote |
| 13 | B | `Theorie_des_Formes` | `théorie-des-formes` | Platon, Aristote, Kant |
| 14 | B | `Teleologie` | `téléologie` | Aristote (+ ligne Périodes) |
| 15 | B | `Zoon_politikon` | `zoon-politikon` | Aristote |
| 1  | A socratique | `Maieutique` | `maïeutique` | Socrate, Platon |
| 2  | A | `Ignorance_socratique` | `ignorance-socratique` | Socrate |
| 3  | A | `Intellectualisme_moral` | `intellectualisme-moral` | Socrate |
| 4  | A | `Examen_de_vie` | `examen-de-vie` | Socrate |
| 5  | A | `Question_socratique` | `question-socratique` | Socrate |
| 6  | A | `Obedissance_a_la_conscience` | `obéissance-à-la-conscience` | Socrate |
| 7  | A | `Socratisme` | `socratisme` | Socrate |
| 16 | C médiévale | `Argument_ontologique` | `argument-ontologique` | Anselme_de_Cantorbery, Guillaume_d_Ockham |
| 17 | C | `Fides_quaerens_intellectum` | `fides-quaerens-intellectum` | Anselme_de_Cantorbery |
| 18 | C | `Satisfaction_vicaire` | `satisfaction-vicaire` | Anselme_de_Cantorbery |
| 19 | C | `Nominalisme` | `nominalisme` | Guillaume_d_Ockham |
| 20 | C | `Realisme_des_universaux` | `réalisme-des-universaux` | Anselme_de_Cantorbery |
| 21 | C | `Scolastique` | `scolastique` | Anselme_de_Cantorbery, Thomas_d_Aquin |
| 22 | C | `Augustinisme` | `augustinisme` | Augustin_d_Hippone |
| 23 | D allemande | `Das_absolute_Ich` | `das-absolute-ich` | Fichte, Kant |
| 24 | D | `Idealisme_subjectif` | `idéalisme-subjectif` | Fichte, Kant |
| 25 | D | `Tathandlung` | `tathandlung` | Fichte, Kant |

Confrères par famille (à mettre dans `Voir aussi` de CHAQUE fiche de la famille, tous les autres) :
- **A (7)** : Maieutique, Ignorance_socratique, Intellectualisme_moral, Examen_de_vie, Question_socratique, Obedissance_a_la_conscience, Socratisme
- **B (8)** : Eudaimonia, Juste_milieu, Les_quatre_causes, Moteur_immobile, Substance_ousia, Theorie_des_Formes, Teleologie, Zoon_politikon
- **C (7)** : Argument_ontologique, Fides_quaerens_intellectum, Satisfaction_vicaire, Nominalisme, Realisme_des_universaux, Scolastique, Augustinisme
- **D (3)** : Das_absolute_Ich, Idealisme_subjectif, Tathandlung

### Liens retours à ajouter dans `C_Philosophes/` (vue inversée — 35 lignes au total)

| Fiche penseur | Lignes à ajouter (1 par concept, à la fin de `## Liens avec d'autres philosophes`) |
|---|---|
| `Socrate.md` | Maieutique, Ignorance_socratique, Intellectualisme_moral, Examen_de_vie, Question_socratique, Obedissance_a_la_conscience, Socratisme |
| `Platon.md` | Maieutique, Eudaimonia, Theorie_des_Formes |
| `Aristote.md` | Eudaimonia, Juste_milieu, Les_quatre_causes, Moteur_immobile, Substance_ousia, Theorie_des_Formes, Teleologie, Zoon_politikon |
| `Kant.md` | Eudaimonia, Theorie_des_Formes, Das_absolute_Ich, Idealisme_subjectif, Tathandlung |
| `Fichte.md` | Das_absolute_Ich, Idealisme_subjectif, Tathandlung |
| `Anselme_de_Cantorbery.md` | Argument_ontologique, Fides_quaerens_intellectum, Satisfaction_vicaire, Realisme_des_universaux, Scolastique |
| `Guillaume_d_Ockham.md` | Argument_ontologique, Nominalisme |
| `Thomas_d_Aquin.md` | Scolastique |
| `Augustin_d_Hippone.md` | Augustinisme |
| `Descartes.md` | (aucun — ne rien ajouter) |

**À NE PAS faire** (dans cette partie, sauf demande explicite de l'utilisateur) :
- ne pas créer de fiche penseur (Xénophon, Abélard, Antisthène n'ont pas de fiche `C_Philosophes/`) ;
- ne pas lier Sophistes ni Mort de Socrate (pas des penseurs fichés) ;
- ne pas lier Galilée (`Galilee.md`) ni Newton aux concepts B : le retour passe par la ligne
  « Périodes » prévue, pas par des liens penseurs.

---

## ÉTAPE 5 — Procédure par famille (répéter 4 fois)

Pour chaque famille **dans l'ordre B, A, C, D** :

1. **Créer les fiches concepts** de la famille : pour chaque ligne de la table, appliquer la
   recette de l'ÉTAPE 3.1 (contenu rédigé depuis la fiche wiki source ; l'exemple Eudaimonia est
   fourni tel quel).
2. **Ajouter les liens retours** : pour chaque ligne de la vue inversée (ÉTAPE 4, 2e table),
   insérer les lignes au format de l'ÉTAPE 3.2 dans la fiche penseur.
3. **Vérifier** (commandes de l'ÉTAPE 6). Tout doit passer. Si un contrôle échoue : corriger,
   relancer ; 2 échecs sur le même point → STOP.
4. **Committer** (un commit par famille, message EXACT ci-dessous) :

```bash
# Famille B (adapter C_Philosophes aux fiches touchées : Aristote, Platon, Kant)
git add E_Concepts/ C_Philosophes/Aristote.md C_Philosophes/Platon.md C_Philosophes/Kant.md
git commit -m "Phase 5 (1/4) - Famille aristotelicienne : 8 fiches E_Concepts + liens bidirectionnels Aristote/Platon/Kant"
```

Messages des 3 familles suivantes :
- `(2/4) - Famille socratique : 7 fiches E_Concepts + liens bidirectionnels Socrate/Platon`
- `(3/4) - Famille medievale : 7 fiches E_Concepts + liens bidirectionnels Anselme/Ockham/Thomas_d_Aquin/Augustin`
- `(4/4) - Famille allemande : 3 fiches E_Concepts + liens bidirectionnels Fichte/Kant`
(Écrire les messages SANS accents dans les noms propres, comme ci-dessus.)

---

## ÉTAPE 6 — Commandes de vérification (après CHAQUE famille)

```bash
# 1. Retours bien présents dans la fiche penseur (adapter <Penseur> et <Dossier>)
grep -c "E_Concepts" C_Philosophes/<Penseur>.md

# 2. La fiche concept lie bien ses penseurs
grep -c "C_Philosophes" E_Concepts/<Dossier>/<Dossier>.md

# 3. Pas d'accents dans les noms de dossiers E_Concepts (doit être VIDE)
ls E_Concepts/ | grep -E '[àâäéèêëîïôöùûüçœ]'

# 4. Pas de fuite LLM dans les nouvelles fiches (doit être VIDE)
grep -rn -iE "(The task is to|Let me |I should |Now the content|^Title: )" E_Concepts/

# 5. Pas de lien wiki depuis l'arborescence du projet (doit être VIDE)
grep -rn "\[\[wiki/" E_Concepts/ C_Philosophes/

# 6. Arbre propre après commit
git status --short    # rien d'attendu, sauf .zcode/ (jamais committé)
```

Compte de contrôle global à la fin : **25 nouveaux dossiers** dans `E_Concepts/`
(`ls E_Concepts/ | wc -l` doit afficher `29` = 4 existants + 25) et **35 nouvelles lignes**
`E_Concepts` dans `C_Philosophes/` (vérifier avec `grep -rc "E_Concepts" C_Philosophes/*.md | awk -F: '{s+=$2} END {print s}'`
: 35 lignes de plus qu'avant l'ÉTAPE 5).

---

## ÉTAPE 7 — Clôture (une fois les 4 familles committées)

1. **`TODO.md`** :
   - dans le bloc « 🎯 À COMMENCER MAINTENANT », remplacer le contenu par :

     ```markdown
     > ### 🎯 À COMMENCER MAINTENANT — unique tâche suivante
     > **Reprendre la Phase 1** : appliquer le procédé « Vague A » aux **~53 fiches restantes** de
     > `C_Philosophes/` (règles : un lien = bidirectionnel, vérifier que le hub cite le penseur
     > avant de lier). La Phase 5 est terminée : les ~25 concepts wiki ont été convertis en fiches
     > `E_Concepts/` avec liens bidirectionnels.
     ```

   - dans la section **Phase 5**, remplacer les deux cases à cocher par :

     ```markdown
     - [x] Décision tracée : conversion (option a) — cf. `wiki/liaison_plan.md`
     - [x] ~25 concepts wiki convertis en fiches `E_Concepts/` (nommage sans accents), liens bidirectionnels vers les fiches penseurs ; entités wiki sans fiche penseur (Xénophon, Abélard, Antisthène, Sophistes, Mort de Socrate) NON traitées (création de fiches penseurs = tâche séparée)
     ```

   - mettre à jour la ligne `> Dernière mise à jour : **<date du jour>**`.
   - dans « État des lieux », mettre à jour la ligne `E_Concepts/` : `✅ 29 concepts (4 + 25 issus du wiki Karpathy, Phase 5)`.

2. **`wiki/liaison_plan.md`** : passer la ligne `> **Stat** : ...` en `> **Stat** : <date du jour> — conversion exécutée (famille B, A, C, D ; 25 fiches E_Concepts + 35 retours).`

3. **Commit final unique** :

```bash
git add TODO.md wiki/liaison_plan.md
git commit -m "TODO + liaison_plan : Phase 5 (conversion wiki -> E_Concepts) terminee, prochaine tache = Phase 1 (~53 fiches)"
```

4. **Rapport final à l'utilisateur** : nombre de fiches créées par famille, nombre de lignes de
   retour ajoutées, liste des commits, et rappel que les fiches penseurs Xénophon / Abélard /
   Antisthène n'ont PAS été créées (tâche séparée si souhaitée).

---

## BRANCHE (b) — Si l'utilisateur choisit « Archiver » au lieu de convertir

Ne suivre QUE ceci, puis s'arrêter :

```bash
mkdir -p _archive
git mv wiki _archive/wiki
git commit -m "Phase 5 : wiki Karpathy archive dans _archive/wiki (decision : archivage, pas de conversion)"
```

Puis mettre à jour `TODO.md` (Phase 5 cochée « archivage tracé », ligne `Dernière mise à jour`,
et dans « Métrique de fin de projet » la ligne `wiki/` cochée), committer `TODO.md` avec le
message : `TODO : Phase 5 tracée (wiki archive), prochaine tache = Phase 1 (~53 fiches)`.

---

## STOP — Dans tous ces cas : ne rien écrire, signaler, attendre

- ÉTAPE 0 : pas de réponse de l'utilisateur sur (a)/(b).
- Une fiche `wiki/concepts/<slug>.md` de la table est absente ou contient des fuites LLM.
- Une fiche `C_Philosophes/<Penseur>.md` de la table n'existe pas, ou n'a pas la section
  `## Liens avec d'autres philosophes` (vérifiée présente dans les 10 fiches au 2026-09-10).
- Un dossier `E_Concepts/<Dossier>/` existe déjà (le sauter et le noter au rapport, sans créer
  de doublon).
- Un contrôle de l'ÉTAPE 5 échoue deux fois de suite sur le même point.
- Toute situation non prévue par ce plan.