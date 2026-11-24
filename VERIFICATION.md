# VERIFICATION — protocole de vérification factuelle et de recherche en ligne

> Comment vérifier ce qui est écrit dans le vault, et où chercher quand une affirmation
> n'est pas déjà sourcée. À lire avant tout **creusement** de fiche
> (cf. [`PLAN.md`](./PLAN.md)) et avant tout commit qui ajoute des dates, des citations
> ou des attributions doctrinales.
> Dernière révision : **2026-09-28** (accessibilité réelle des sources remesurée ; deux pièges de
> mesure produisaient de faux « inaccessibles » — voir la section dédiée plus bas).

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
| Wikisource (fr / de / it / en) | https://fr.wikisource.org · de · it · en | Textes traduits ; *Vies* de Diogène Laërce, livre V. ⚠️ **le texte est dans les sous-pages**, jamais dans la page-racine (voir plus bas) |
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

- **Référence héritée non refaite.** Le lot du 23-09 portait, sur Plotin I.6.8, « écho d'Homère,
  *Odyssée* XX.269 » : **aucun témoin consulté n'atteste ce vers** — ni Bouillet (dont l'apparat du
  livre VI ne mentionne ni Homère, ni Ulysse, ni l'*Odyssée*), ni MacKenna, ni les sources secondaires
  du 28-09. Le vers homérique réellement mobilisé sur ce thème du *nostos* est ***Odyssée* V, 399**,
  cité par Porphyre *VP* 22.27 (d'après Lamberton, *Homer the Theologian*). **Leçon** : une référence
  précise et plausibile est *plus* dangereuse qu'une absence de référence — elle n'est jamais
  recoupée par le lecteur. Remonter à l'apparat de l'édition, et écrire « non attesté » plutôt que
  de laisser un numéro inventé ou déplacé.
- **Collation annoncée et non faite.** Le bloc « Citations marquantes » de `Plotin.md` affirmait des
  traductions « collationnées avec MacKenna et le texte de référence Henry–Schwyzer » : seule I.6.8
  était collationnée, l'édition critique n'avait pas été ouverte. **Une fiche ne doit revendiquer
  que la vérification réellement effectuée** — dater et chiffrer l'état réel (« 7/7 mot à mot sous
  Bouillet, 1/7 collationnée avec MacKenna, 0/7 sur Henry–Schwyzer »).

- **Un écart d'un mot passe pour un écart de fond** (2026-11-06). Sur `Nouveau_Christianisme`, la
  fiche portait « parce que jusqu'à cette époque il **était** supérieur aux laïques » là où la
  source dit « il **a été** supérieur ». Une collation « mot à mot » échoue sur un seul verbe :
  comparer caractère à caractère, pas à l'œil, et ne jamais conclure d'un seul passage lu vite.
- **Les marqueurs de note faussent la collation** (2026-11-06). Dans le texte Wikisource des
  *Origines*, le marqueur `[25]` est posé entre « administrative » et le point : une recherche
  par sous-chaîne échoue alors que la citation est exacte. Neutraliser `[\d+]` avant de conclure.
- **La typographie de la transcription n'est pas le texte** (2026-11-06). Espaces insécables et
  apostrophes courbes de Wikisource produisent des désaccords apparents sur des citations
  parfaitement exactes : normaliser (`\u00a0`, `\u2019`) **avant** de conclure à une erreur.
- **Une fiche d'œuvre et sa fiche d'auteur doivent concorder sur les faits** (2026-11-06). La
  fiche d'œuvre annonçait « onze volumes » pendant que la fiche d'auteur annonçait « Six
  volumes » pour la même œuvre : créer une fiche ne dispense pas de relire la fiche liée.
- **Un artefact de texte peut passer tous les garde-fous** (2026-11-06). « cartes deonado le
  Comité ecclésiastique » est resté dans une fiche sans que `artifact_check.py` (ni
  `citation_check.py`) ne le signale : le contrôle de veracité du texte reste **humain**.
- **Collationner un extrait ne suffit pas à attester une édition** (2026-11-06). Le texte
  Wikisource du *Nouveau Christianisme* est la réimpression des *Œuvres complètes* (Dentu, 1869,
  p. 99-192) qui porte la page de titre de 1825 : écrire « source primaire : 1825 » était faux
  même si les citations, elles, étaient exactes. Toujours nommer l'édition **réellement ouverte**
  — l'en-tête de la page Wikisource la donne.
- **Une formule de mémoire peut n'exister dans aucun texte** (2026-11-06, 2ᵉ session). La fiche
  Dewey attribuait à *The Public and Its Problems* (1927) la formule « l'avance de l'éthique et
  de l'esthétique » : **0 occurrence** de « aesthetic » dans l'ouvrage entier (PG 71000). Une
  formule précise et convaincante est aussi dangereuse qu'un numéro inventé : **compter
  l'occurrence (0 ou 1) avant de propager la formule à un autre concept** — la propager dans
  `E_Concepts/Progres` l'aurait figée dans un hub à 102 liens.
- **Une fiche d'œuvre qui cite un penseur lui impose un retour** (2026-11-06). `Democracy_and_Education`
  pointait vers Peirce, James, Rorty et Marx : la règle « hub → penseur ⇒ retour exigé »
  (`scripts/verify_links.py`, `check_bidirectional`) a imposé **4 réciprocités dans leurs fiches**,
  à poser dans le **même commit** que l'œuvre, sinon le garde-fou signale les manques.
- **La convention du pipe échappé est par fichier, pas globale** (2026-11-06). Le vault compte
  383 liens `[[cible\|libellé]]` contre 6 858 `[[cible|libellé]]` : le majoritaire n'échappe pas,
  mais 42 fichiers le font. Le parseur tolère les deux (`split('|')[0]` puis `rstrip('\\')`).
  **Suivre la convention dominante du fichier édité** — sinon l'ancre de remplacement échoue sur
  un caractère invisible.
- **Une citation exacte peut être mal localisée** (2026-11-06, 3ᵉ session). Sur *First Principles*,
  2 citations sur 3 portaient la bonne phrase mais la **mauvaise localisation** : annoncées
  « Part. II, ch. II, § 42/43 », elles sont en réalité en **ch. I, § 40** et **ch. I, § 41** —
  la colonne « Part. II » avait été recopiée sans être recomptée. Une collation « mot à mot »
  ne vérifie que le **texte** : la **référence** (partie, chapitre, §, page) doit être **relevée
  séparément** sur le texte, en comptant les marqueurs, pas recopiée d'une autre fiche.
- **Une citation en majuscule ne se retrouve pas en minuscule** (2026-11-06). « the phenomena »
  (fiche) contre « The phenomena » (source) : **0 occurrence** de la forme de la fiche. La
  recherche de fragments doit être faite sur le texte **tel quel**, et le fragment cité doit
  commencer au début réel de la phrase.
- **Un garde-fou mécanique ne voit pas une formule inventée** (2026-11-06). La porte de qualité
  (`scripts/quality_gate.py`) ferme la porte sur un lien cassé, un `INDEX.md` périmé ou une
  localisation impossible à automatiser — pas sur une formule fausse ni sur une paternité
  douteuse. **Les garde-fous garantissent la forme, pas la véracité** : le contrôle humain
  reste requis, et c'est lui qui a trouvé les 3 défauts du lot Spencer.
- **Sur macOS, un lien à la mauvaise casse passe tous les garde-fous** (2026-11-06). Le système
  de fichiers de la machine de travail est **insensible à la casse** : `[[C_Philosophes/Zenon_de_kition]]`
  résout vers `Zenon_de_Kition.md` sans broncher — `verify_links` voit « AUCUN lien cassé ». Sur
  Linux, donc en CI, le même lien est **cassé** : le premier run de la porte a trouvé 3 liens de
  ce type (`Seneque`, `Epictete`, `Marc_Aurele`). **Vérifier la casse des cibles**, et faire
  tourner la CI sur Linux — la 7ᵉ porte de `quality_gate.py` (« casse des liens ») rend l'écart
  visible même en local.
- **Un éditeur qui bloque `curl` peut se lire par le navigateur** (2026-11-06). `osho.com` renvoie
  **403** à `curl` (Cloudflare), et le proxy de lecture `r.jina.ai` bute sur le même challenge — mais
  le **navigateur intégré** passe la vérification et accède à la **bibliothèque officielle**
  OSHO International Foundation (`shop.osho.com`), dont les fiches produit publient des
  **extraits intégraux** du texte. C'est une **voie de collation primaire légitime** quand le livre
  est hors du domaine public : la bibliothèque de l'éditeur est la source, et non un extrait de
  moteur de recherche. **Corollaire utile** : l'éditeur donne parfois le **repère de chapitre** de
  l'extrait (ici « *Excerpts from: The Book of Secrets, Chapter 33* ») — ce qui permet une
  localisation exacte, là où le reste du texte primaire reste inaccessible.
- **Le folio d'une transcription Wikisource proofread est imbriqué — et caché dans le `<noinclude>`**
  (2026-11-16, *L'Essence du christianisme*). Le gabarit de folio n'est pas `{{nr|N}}` mais
  `{{nr|N|{{pc|essence du christianisme}}|}}` (recto) ou `{{nr||{{pc|…}}|N}}` (verso). Deux pièges
  se combinent : (1) un `split("|")` naïf **coupe le gabarit imbriqué** et renvoie un folio
  parasite (« essence du christianisme }} ») — il faut découper sur `|` **à profondeur 0** ;
  (2) le `{{nr|…}}` est souvent **à l'intérieur du `<noinclude>`**, donc l'extraction doit précéder
  le nettoyage du wikitext, sinon le folio disparaît. En prime, une **page de titre de partie**
  (ouverture de partie) n'a **pas** de folio imprimé : son numéro se déduit de l'offset, pas du
  gabarit. Corollaire : **l'ordre du scan est porté par le titre** de la page (`…pdf/N`), pas par
  le `pageid` — trier les `pageid` mélange le livre et produit une pagination fausse.
  **Vérification** : `folio = scan − 11` doit tenir sur *toutes* les pages du corps, pas sur deux
  ou trois témoins.
- **Ne pas retirer le worktree qui est le répertoire de travail de la session** (2026-11-06). La

  convention du dépôt veut que le worktree de session soit retiré **en fin de session** — mais
  le retirer **pendant** la session supprime le répertoire de travail de l'agent : plus aucune
  commande ne s'exécute (« Working directory does not exist »). Faire le retrait **en tout
  dernier geste**, et savoir le rattraper : un `write` dans ce chemin recrée l'arborescence
  (il crée ses parents) et rend la main.
- **Chapitre et section confondus dans une citation virale** (2026-11-18). La citation
  d'Arendt « The sad truth of the matter… » circule avec la référence « 3ᵉ partie, chap. 18
  ("The two-in-one") ». Le volume I de *The Life of the Mind* n'a **pas** de troisième partie :
  il est découpé en chapitres I-IV, eux-mêmes subdivisés en paragraphes numérotés — la référence
  exacte est **chap. III (« What Makes Us Think? »), § 18, p. 180**. « Chapitre 3, section 18 »
  a été recopié comme « 3ᵉ partie, chap. 18 ». Vérifier la **hiérarchie réelle** sur le sommaire
  imprimé avant de recopier une référence, même (surtout) quand elle a l'air précise.
- **Une citation sortie de ses parenthèses change de statut** (2026-11-18). La phrase d'Arendt
  est, dans le texte, **entre parenthèses** et son point tombe à l'intérieur : c'est une
  concession latérale, pas une thèse. Les citations qui la donnent détachée, avec un point final
  ajouté, en font un aphorisme — et c'est ainsi qu'elle est devenue un slogan. **Noter la
  ponctuation de l'original** quand elle porte le sens, et le dire dans la fiche.

- **La pagination imprimée d'un exemplaire ancien peut être discontinue — et l'index final ne la répare
  pas** (2026-11-24). Sur l'exemplaire de 1576 des *Six Livres de la République* (Bodin ; BnF Gallica
  `btv1b86268103`), la loi **page imprimée = scan − 20** a été vérifiée sur 14 pages, mais **six pages
  portent un folio qui ne suit pas la suite** : le scan 134 porte le folio « **115** » pour un texte que la
  *Table des matières* renvoie à la p. **134**, et les scans 290-291 portent les folios « **258-259** »,
  insérés entre les p. 268 (scan 288) et 273 (scan 293). Les deux cas ont été **vérifiés sur l'image** : le
  folio fautif est bien **imprimé tel quel** — ce n'est donc pas un simple artefact de transcription.
  **Règle** : (1) lire le folio **sur l'image**, ne jamais le déduire d'un offset ni d'un gabarit transcrit ;
  (2) croiser avec l'index final, excellent instrument de navigation (renvois paginés) mais dont la
  pagination peut être elle-même en désaccord avec l'imprimé ; (3) ne pas traiter une page mal foliotée
  comme la preuve d'une pagination continue. Ici, les **12 citations retenues** sont hors des pages
  atypiques : leur folio a été lu sur l'image.
- **La transcription Wikisource peut être modernisée page par page** (2026-11-24). Sur le même ouvrage, la
  *Préface* et le *Sommaire des chapitres* sont transcrits en **français moderne** (« gouvernement »,
  « sujets », « Xénophon ») tandis que le corps du texte garde l'orthographe de 1576 (« gouuernement »,
  « ſujets », « Xénophon ») : les niveaux de relecture sont **1** sur 467 pages sur 500. Une transcription
  « lisible » n'est donc pas une transcription fidèle : **collationner sur l'imprimé**, comme pour Bruno.

- **« The job was not started » n'est pas un échec de contenu** (2026-11-24). Le run GitHub
  Actions peut échouer **sans que le job ait jamais tourné** : l'annotation « *The job was not
  started because recent account payments have failed or your spending limit needs to be
  increased* » vient de la **facturation du compte**, pas du dépôt. Le diagnostic se fait sur
  `gh run view <id>` (section *Annotations*) — pas sur le log du job, qui n'existe pas. Vérifier
  le garde-fou **en local sur l'arbre exact poussé** avant de conclure à un défaut de contenu.
  **Contournement retenu pour ce coffre** : un runner self-hosted sur le Zotac
  (`zotac-philo-1`, étiquette `philo-ci`, installé par `scripts/setup-ci-runner.sh`) — les
  minutes GitHub-hosted ne sont pas consommées. ⚠️ **Rappel** : un runner self-hosted sert **un
  seul dépôt** ; ceux de RIF (Mac Studio ×6, Zotac ×2) sont enregistrés sur `soloofboom/rif` et
  **ne peuvent pas** exécuter le job du coffre, même avec un `runs-on` qui correspond à leurs
  étiquettes.
  **Vérifié le 2026-11-24** : la voie self-hosted **contourne effectivement le blocage** — le job
  a démarré et s'est terminé vert en 55 s (`Runner name: 'zotac-philo-1'`). La suspension de
  compte ne gèle donc pas les dépôts privés pour les runners self-hosted.

## Outils de recherche web de cette machine (état vérifié le 2026-09-28)

> Le provider par défaut est **`ollama`** (`~/.pi/agent/web-search.json`, `searchProvider`). Il
> n'est **pas** faible : il renvoie le **texte intégral scrapé** de chaque résultat, ce qui déborde
> la coupure de sortie de l'outil et **enterre les URLs** (la ligne `Source: …` est en fin de bloc).
> « La recherche ne marche pas » était presque toujours « la sortie a été tronquée ».

**Discipline d'appel — à appliquer systématiquement :**

1. `numResults` : **3** au plus, **une requête par call** (jamais `queries` × 5-6 : ~150 KB).
2. `domainFilter: ["-archive.org", "-plzhalp.us", "-scrape.sacred-texts.com"]`. Un URL
   `archive.org/stream/…` revient en **blob OCR d'environ 1 000 000 d'octets** (mesuré) — c'est ce
   qui a détruit la sortie lors de la session du 28-09. `maxInlineContentChars` ne plafonne **pas**
   les résultats de recherche : seule la coupure de l'harness (50 KB) s'applique.
3. **Miroirs** : `sacred-texts.com` / `scrape.sacred-texts.com` / `sacred.plzhalp.us` sont la **même
   page** — `numResults: 5` ≈ 2 pages uniques. Dédupliquer mentalement avant de conclure à un
   « consensus des sources ».
4. Les résultats complets sont **stockés** : relire par
   `get_search_content(responseId, findText: "…")` plutôt que de se fier au bloc tronqué.
5. **Séparation des rôles** : `source_check` pour **localiser** (liste d'URLs compacte),
   `fetch_content` pour **prouver** (texte exact d'une URL), `web_search` pour **ouvrir des pistes**.
   Un extrait de recherche n'est pas une preuve (règle 5 d'`AGENTS.md`).
6. `curl` direct + `grep` **hors contexte** est la meilleure façon de collationner beaucoup de
   citations : `fr.wikisource.org` répond en 200 avec un `User-Agent` d'usage (l'API `action=parse`
   sans UA renvoie 403). Les 7 citations de Plotin ont été vérifiées ainsi, sans saturer la session.

## Accessibilité réelle des sources (remesurée le 2026-09-28)

> `AGENTS.md` affirmait : « `zeno.org` et `de.wikisource.org` sont **inaccessibles** depuis cette
> machine ». **`zeno.org` : confirmé. `de.wikisource.org` : faux.** Les deux pièges ci-dessous ont
> fabriqué la fausse conclusion — ils entrent donc dans le protocole, parce qu'ils produisent des
> faux négatifs **silencieux**.

| Hôte | Verdict (mesuré) | Preuve |
|---|---|---|
| `fr.wikisource.org` | ✅ | `Destination de l’homme/Texte entier` → **360 744 o** de prose ; `…(Louandre)/Le Prince/Texte` → **204 788 o** |
| **`de.wikisource.org`** | ✅ (contrairement au doc) | 200 sur `Hauptseite` **et** sur l'API · `Thesen über Feuerbach` = 9 066 o |
| `it.wikisource.org` | ✅ | `Il Principe/` → **27 sous-pages** · `Discorsi sopra la prima Deca…/` → **148 sous-pages** |
| `en.wikisource.org` | ✅ | `Fichte's Science of Knowledge` (éd. Knight) et `The Prince` présents |
| **`zeno.org`** | ❌ injoignable | `curl` **exit 28** (timeout 18-20 s), **0 octet reçu** → le claim est vrai |
| `britannica.com` | 🟡 | **403** en curl direct ; le scraper `ollama`, lui, y passe |
| `gallica.bnf.fr` | 🟡 | 200 ou **400 selon l'ark** (un ark inexistant renvoie 400 — ce n'est pas un défaut réseau) |
| `perseus.tufts.edu` · `gutenberg.org` · `archive.org` | ✅ | 200 (23 961 / 30 438 / 1 872 o en page d'accueil) |
| `osho.com` · `shop.osho.com` | 🟡 | **403 en `curl`** (Cloudflare) — **atteignable par le navigateur intégré**, qui passe le challenge ; la bibliothèque de l'éditeur y publie des **extraits intégraux** de plusieurs livres (voir le piège du 2026-11-06) |

### Les deux pièges qui produisent de faux « inaccessibles »

1. **L'API MediaWiki est à `/w/api.php`, pas `/api.php`.** `/api.php` renvoie un **404 de 16
   octets** disant `File not found.` — pris pour un blocage d'hôte, il fait conclure à tort que tout
   le domaine est mort, et l'on renonce à un corpus qui existe. Toujours vérifier la **racine du
   site** (`/wiki/Hauptseite`, `/wiki/Wikisource:Accueil`) avant de déclarer un domaine inaccessible.
2. **Une page-racine Wikisource est une coquille de navigation.** `Die Bestimmung des Menschen`
   (de.wikisource) rendu = **6 039 o** dont le menu (`Hauptseite … Pagine speciali`) fait l'essentiel
   : on le lit comme une page vide, puis comme un domaine inaccessible. **Le texte est dans les
   sous-pages.** Recette éprouvée :

   ```bash
   UA="Mozilla/5.0 (X11; Linux x86_64) research/1.0"
   # 1. énumérer les sous-pages du titre
   curl -sSL -m 25 -A "$UA" -o /tmp/x/list.json \
     "https://fr.wikisource.org/w/api.php?action=query&list=allpages&apprefix=<Titre>/&aplimit=200&format=json"
   # 2. récupérer le HTML rendu de chaque sous-page (segments encodés séparément), puis grep hors contexte
   curl -sSL -m 40 -A "$UA" -o /tmp/x/livre.html "https://fr.wikisource.org/wiki/<Titre>/<Sous-page>"
   grep -n -i -E "fragment de citation" /tmp/x/*.html      # jamais de lecture pleine page en contexte
   ```

   ⚠️ `action=parse&prop=wikitext` **et** `action=query&prop=revisions&rvprop=content&rvslots=main`
   m'ont rendu **0 octet** sur trois sous-pages qui contenaient pourtant du texte : **ne pas s'y
   fier**. Le **HTML rendu** est la seule voie éprouvée sur cette machine.

### Corpora localisés pour la dette de revue (mesures du 28-09)

| Fiche | Édition nommée par la fiche | Corpus **atteint** | Volume |
|---|---|---|---|
| `Machiavel` | trad. **J.-V. Périès**, éd. **Ch. Louandre, 1855** | 🟢 fr `Œuvres politiques de Machiavel (Louandre)/` — **15 pages** : `Le Prince/Texte`, *Discours sur la première décade* (Livre 1-3, Avant-propos, Dédicace, Appendice), `Biographie`, `Avertissement` ; le nom **Périès** y apparaît | **205 Ko** |
| `Machiavel` | texte italien | 🟢 it `Il Principe/` (27 pp.) · `Discorsi sopra la prima Deca di Tito Livio/` (148 pp.) | — |
| `Fichte` | *Destination de l'homme* III | 🟡 **attention** : fr `Destination de l'homme/` (5 pages) existe, mais l'édition rendue est la **traduction d'Auguste Barchou de Penhoën, Paulin, 1832** — ni l'édition de 1800, ni Barni (le nom « Barni » n'y figure pas) | 361 Ko |
| `Fichte` | *Grundlage* I §1 · *Naturrecht* I §1 · IIᵉ/VIIᵉ *Discours à la nation germanique* | 🔴 **absents des quatre Wikisource** : `Reden an die deutsche Nation` et `Grundlage der gesammten Wissenschaftslehre` sont des pages **inexistantes**, non des pages inaccessibles → IEP + *Gesammelte Werke* (Breazeale) ou archive.org téléchargé en local | — |
| `Feuerbach` | *L'Essence du christianisme* | 🟢 fr `Essence du Christianisme` + `Essence du christianisme/Deuxième partie/` — **33 sous-pages** (chap. 20 et suivants) | 22,6 Ko/chap. |
| `Feuerbach` | *Thesen über Feuerbach* (Marx, 1845) | 🟢 de `Thesen über Feuerbach` (9 066 o) | — |
| `Galilee` · `Taine` | — | non sondé ce jour (la revue le fera) ; Gallica reste la voie pour Taine | à mesurer |

**Ce que ça change, concrètement** : pour `Machiavel`, les 12 citations sont collationnables **sur
l'édition que la fiche nomme elle-même** — l'excuse de la « page citée d'une édition non ouverte »
tombe. Pour `Fichte`, l'avertissement est plus fin : le seul texte français atteignable de la
*Destination de l'homme* est **Barchou de Penhoën (1832)**, qui reorganise l'œuvre de 1800 ; une
citation marquée « III » ne se vérifie donc **ni** contre l'édition allemande de 1800 **ni** contre
Barni, et le pied de fiche doit **nommer l'édition réellement ouverte** — à défaut, dire
« reproduite par une source secondaire ».

**État des providers et des modèles :**

- `ollama` (search) : **configuré et bon** — index réel, et son scraper passe sur des pages qui
  renvoient **403** en curl direct (`sacred-texts.com`). Ne pas retirer `"ollama"` de
  `fetchRouting.providers`.
- `brave`, `openai` : **sans clé** → indisponibles. `parallel-mcp`, `duckduckgo`, `kimi`, `exa`,
  `perplexity`, `serpapi`… : non configurés ; certains ne sont jamais choisis par `auto`.
- `provider` en **tableau** (`["brave","exa"]`) : documenté comme valide, **refusé par le schéma
  d'appel de cet harness** → un seul provider en chaîne par call.
- `summaryModel` : `minimax/MiniMax-M2.7:low` (formats `provider/modèle[:réflexion]` ; suffixes
  `off/minimal/low/medium/high/xhigh/max`). **Un `summaryModel` introuvable ne déclenche aucune
  erreur** : le module retombe silencieusement sur un résumé déterministe, ce qui ressemble à un
  provider « nul ». Après tout changement de modèle, **tester** avec `workflow: "auto-summary"`
  et `numResults: 1`.
- ⚠️ Deux chemins d'accès à Ollama coexistent et ne se ressemblent pas : l'outil intégré passe par
  `https://ollama.com/api/web_search` (hébergé, `OLLAMA_API_KEY`), le paquet `@ollama/pi-web-search`
  par `localhost:11434/api/experimental/web_search` avec l'hôte **codé en dur** (ignore `OLLAMA_HOST`),
  en enregistrant ses **propres tools homonymes**. Désinstallé le 28-09.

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
- ⚠️ **Troisième angle mort de mesure (découvert le 2026-09-28) : « 0 lien cassé » ne couvre que les
  wikilinks.** `scripts/verify_links.py` ne parse que `[[…]]` (un seul `re.compile` de chemin, aucun
  motif markdown) : les **114** liens Markdown `[Titre](../C_Philosophes/X.md)` disséminés dans **13**
  fiches de période (`05_XIXe_Siecle/periode.md` en porte 34, `04_Modernite` 20, `03_Renaissance` 11,
  `06_Xxe_Siecle` 13, `02_Moyen_Age` 10, `07_Contemporain` 7…) sont **totalement ignorés** du contrôle
  — et donc du compteur de 3288 liens, comme des **39 retours bidirectionnels**.
  Remesuré manuellement ce jour (résolution des chemins) : **0 cassé** parmi eux — mais rien, dorénavant,
  ne le garantira. **Ne donc pas écrire « le vault est sans lien cassé » sans préciser** : « sur les
  wikilinks contrôlés par le script ».
