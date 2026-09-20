# VERIFICATION — protocole de vérification factuelle et de recherche en ligne

> Comment vérifier ce qui est écrit dans le vault, et où chercher quand une affirmation
> n'est pas déjà sourcée. À lire avant tout **creusement** de fiche
> (cf. [`PLAN.md`](./PLAN.md)) et avant tout commit qui ajoute des dates, des citations
> ou des attributions doctrinales.
> Dernière révision : **2026-09-19**.

## Règle d'or

Une fiche n'est pas un essai : **chaque date, citation, attribution et référence doit avoir un
statut explicite**. Trois statuts seulement :

1. **Attesté dans l'œuvre** → citer la référence exacte : numéro **Bekker** pour Aristote
   (*Politique*, I, 1253a), **Stephanus** pour Platon (*République*, VI, 488a), chapitre/§ pour
   Diogène Laërce (V, 18).
2. **Rapporté par une source ancienne** (donc de seconde main) → écrire
   `(attribué, <source>)`, jamais une citation sèche. Exemple en place dans
   `C_Philosophes/Aristote.md` : « Les racines de l'éducation sont amères… (attribué, Diogène Laërce, V, 18) ».
3. **Non vérifié** → le dire. Mieux vaut une fiche avec `*Fact-check : reste à vérifier — …*`
   qu'une affirmation fausse présentée comme un fait.

Interdits : inventer une source, présenter un proverbe comme une citation de première main,
citer une page qu'on n'a pas ouverte (un extrait de résultat de recherche n'est pas une preuve).

## Sources, par ordre de priorité

| Source | URL | Pour quoi |
|---|---|---|
| Perseus Digital Library | https://www.perseus.tufts.edu/hopper/ | Texte grec/latin **avec numérotation Bekker/Stephanus** : la référence qui tranche |
| Stanford Encyclopedia of Philosophy (SEP) | https://plato.stanford.edu/ | Doctrine, débats, état de la recherche |
| Internet Encyclopedia of Philosophy (IEP) | https://iep.utm.edu/ | Doctrine, notices plus courtes |
| Britannica | https://www.britannica.com/biography/ | Chronologie biographique (dates, lieux, charges) |
| Wikisource (fr / en) | https://fr.wikisource.org · https://en.wikisource.org | Textes traduits ; *Vies* de Diogène Laërce, livre V |
| Remacle | https://remacle.org/ | Textes grecs/latins traduits en français |
| Gallica (BnF) · Persée · Cairn | https://gallica.bnf.fr · https://www.persee.fr · https://shs.cairn.info | Sources savantes francophones |
| ToposText · Loeb Classical Library | https://topostext.org · https://www.loebclassics.com | Passages numérotés, bilingues |
| Wikipedia | — | **Dépannage uniquement** (chronologie grossière) ; jamais seule, jamais pour une doctrine |

Le couple qui tranche presque tout : **Perseus pour la référence, SEP pour l'interprétation.**

## Procédure en 5 étapes

1. **Extraire** les affirmations vérifiables de la fiche : dates et lieux de vie, titres et dates
   d'œuvres, citations (texte + référence), attributions doctrinales, faits de postérité
   (qui reprend qui, qui condamne quoi, quand).
2. **Chercher** chaque item (voir les requêtes types ci-dessous) et **noter la référence exacte**
   obtenue, pas l'URL de la page d'accueil.
3. **Corriger** la fiche : référence exacte ajoutée, citation douteuse convertie en
   `(attribué, <source>)`, divergence de notices signalée dans la prose.
4. **Consigner** le résultat en pied de fiche : `*Fact-check : <date> — vérifié : … ; reste à
   vérifier : …*`. Rien ne doit disparaître sous le tapis.
5. **Reporter** dans [`TODO.md`](./TODO.md) (ligne « Dernière mise à jour » + entrée détaillée).

Un audit complet d'une fiche peut être délégué au skill **`philo-verify`** (voir plus bas) ;
les points ci-dessus restent la référence si le skill n'est pas disponible.

## Requêtes types (modèles à copier)

- **Citation suspecte** : `"<phrase entre guillemets>" Aristotle attributed apocryphal`
- **Référence d'une citation** : `"<phrase>" <Œuvre> <numéro Bekker>` puis **vérifier sur Perseus**
  (le texte grec tranche : « παρὰ τὰ μόρια » ≠ « plus grande que la somme »).
- **Chronologie** : `<philosophe> <fait> <année>` et **croiser deux sources** (Britannica + SEP) ;
  si elles divergent, écrire les deux versions dans la fiche.
- **Attribution d'une parole** : `<phrase> Diogenes Laertius <livre>` → Wikisource livre V pour les
  péripatéticiens.
- **Mot grec** : `<translittération> Liddell Scott Perseus`
- **Postérité** : `<auteur moderne> <philosophe ancien> reception influence` (visera SEP/IEP, pas
  les blogs de citations).

## Pièges connus (cas réellement rencontrés dans ce vault)

- **Faux attribués.** « Le tout est plus que la somme de ses parties » n'est pas d'Aristote : le
  texte dit que « le tout est quelque chose **à côté** des parties » (*Métaphysique*, H, 1045a8-12).
  La formule populaire et la formule exacte ne disent pas la même chose (quantité vs ontologie).
- **Citations de seconde main.** Les paroles rapportées par Diogène Laërce (~500 ans après) sont
  des **dits attribués**, pas des citations d'œuvre : les marquer `(attribué, …)`.
- **Formules « amplifiées ».** « Platon m'est cher, mais la vérité l'est plus » est une amplification
  tardive de *Éthique à Nicomaque*, I, 1096a ; garder la version populaire **en annotant** le grec.
- **Notices divergentes.** Pour Aristote : préceptorat d'Alexandre en 343/342 et **pour deux ou trois
  ans seulement** (Britannica) ; Diogène Laërce place son départ de l'Académie **avant** la mort de
  Platon, la chronologie classique en 347 → signaler les deux plutôt que trancher en silence.
- **Numérotation.** Toujours donner la référence canonique (Bekker / Stephanus / livre-§). Une
  citation sans référence est une affirmation non vérifiable.
- **Homonymes.** Pierre de la Ramée = Petrus Ramus ; Al-Ghazali = Algazel (latin) ; Averroès =
  Ibn Rushd ; Aristote d'Athènes ≠ le Stagirite.

## Skill `philo-verify`

Disponible localement dans `.agents/skills/philo-verify/` (`SKILL.md` + `research.sh`) : extraction
des affirmations, requêtes filtrées, croisement des sources, **rapport avec scores de confiance et
corrections suggérées**. C'est l'outil d'un audit complet (fait pour Platon le 2026-09-19 : 4
corrections posées).

⚠️ `.agents/` est **hors dépôt** (`.gitignore`) : si le skill n'est pas présent sur la machine, ce
document suffit — la procédure en 5 étapes et le tableau de sources sont autoportants.

## Limites assumées

- Une recherche qui ne donne rien ne prouve pas la fausseté : écrire « non vérifié », pas
  « faux ».
- Les sources en ligne vieillissent (URL mortes) : privilégier Perseus/SEP/Britannica et citer
  l'**œuvre + référence**, qui restent valides même si le lien casse.
- Le fact-check ne s'applique pas aux liens internes du vault : ceux-là sont du ressort de
  `scripts/verify_links.py` (voir [`PLAN.md`](./PLAN.md)).
