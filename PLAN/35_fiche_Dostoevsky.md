# 35. SESSION 2026-11-30 — fiche Dostoïevski, puis vérification de cette fiche

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commits : **`4f518af`** (création), **`2d447cb`** (vérification),
> **`9e2c17a`** (approfondissement).

**Ce qui a été fait.** La fiche manquante, attendue par trois fiches qui la mentionnaient en texte
seul : `C_Philosophes/Fiodor_Dostoievski.md` (renommée depuis `Fedor_Dostoevsky.md`), 144ᵉ penseur
de `C_Philosophes/`.

- **Biographie** : 1821-1881, Moscou → Saint-Pétersbourg ; Académie du génie Nicolas (entré en
  janvier 1838) ; carrière littéraire à partir de 1844 ; cercle Petrachevski, arrestation en
  avril 1849, verdict du 19 décembre, simulacre d'exécution le 22 décembre 1849 ;
  quatre ans de bagne à Omsk ; six ans de service militaire en Sibérie, jusqu'en 1859 ;
  mariages de 1857 (Issaïeva) et 1867 (Snitkina, la sténographe) ; quatre enfants dont Lioubov.
- **Œuvres majeures** : 15 lignes, avec les titres français exacts.
- **Idées clés** : 10, dont la moralité sans immortalité, la théodicée des enfants, le Grand
  Inquisiteur, le nihilisme des *Démons*.
- **Maillage** : §X de `05_XIXe_Siecle/periode.md` ; Sartre (2 passages + pied de fiche), Camus,
  Vladimir_Soloviev ; 8 concepts, 2 disciplines.

## 35.1 — La vérification a démenti la fiche, et c'est le résultat principal

La première version (`4f518af`) annonçait « **5 citations collationnées** sur la traduction
Mongault ». **Je ne les avais pas retrouvées** au moment de l'écrire : les recherches sur
Wikisource fr pour « tout est permis », « Mioussov », « anthropophagie » rentraient vides, et j'ai
écrit la fiche en supposant les citations justes. C'est exactement ce que `VERIFICATION.md`
interdit — « citer une page qu'on n'a pas ouverte ».

Reprise méthodique, sur les pages rendues par `action=parse` de Wikisource fr (transcription de
Mongault, NRF 1935, t. I), chaque page portant ses propres ancres `pagenum` :

| Défaut | Constat |
|---|---|
| Citation **inventée** | « si l'on détruisait la foi des hommes en leur propre immortalité, rien n'est plus malveillant que la loi » (§ Idées clés) n'existe pas dans le roman — supprimée |
| Passage **découpé et inversé** | « Je préfère garder mes souffrances… » puis « C'est ce que je fais… » sont **le même passage continu** (p. 259), donnés en deux blocs dans l'ordre inverse |
| **Œuvre inexistante** | « *Lettres d'un écrivain russe* » (1873-1880) — supprimée ; le vrai titre est *Journal d'un écrivain* |
| **Titres français faux** (3) | *Notes de sous-sol* → *Les Carnets du sous-sol* ; *Le Jeune* → *L'Adolescent* ; *Netochka Nészvanova* → *Netotchka Nezvanova* |
| **Dates fausses** (3) | « condamnation à mort (16 novembre 1849) » → verdict du 19 décembre 1849 ; « démission (1846) » → carrière littéraire 1844, démission du service militaire en 1859 ; « retour en 1856 » → retour à Saint-Pétersbourg en 1859 |

Les cinq citations, une fois cherchées pour de bon, étaient **verbatim** ; le mal n'était donc pas
dans le texte mais dans la **méthode** : une fiche peut être juste et malhonnête.

## 35.2 — Ce que la vérification a produit : la page, et le passage-source

- **6 citations** désormais, chacune avec sa page imprimée : II, VI, **p. 77** et **p. 78** ;
  V, IV, **p. 251** et **p. 259** ; V, V, **p. 270** et **p. 272**.
- Un **contrôle automatique** a été écrit pour l'occasion : extraction de chaque bloc `> « … »` de
  la fiche, normalisation (apostrophes, espaces insécables, appels de note), recherche de chaîne
  dans le texte de la page, comparaison avec la page citée. Résultat : **6/6 verbatim, pages
  exactes**. La pagination a été contrôlée sur les bornes de chapitre données par l'en-tête de la
  page Wikisource (`p. 250-260` pour les pages 256-266 ; `p. 260-279` pour 266-285 — décalage
  constant +6, vérifié aux deux extrémités).
- **Le passage-source de « tout est permis »** est enfin localisé : II, VI, **p. 77**, propos
  d'Ivan **rapportés par Mioussov** — « tout sera autorisé, même l'anthropophagie ». C'est ce que
  la fiche de Sartre appelait « une formule antérieure » sans jamais la donner. Elle l'a
  maintenant, avec la page.
- Divergences de notices **écrites comme telles** : fin de peine 23 janvier 1854 (fr) ou
  libération le 14 février 1854 (en) ; mariage de 1857 donné au 6, au 7 ou au 15 février selon les
  notices.

## 35.3 — L'approfondissement (`9e2c17a`, 2026-12-01)

La fiche passe de 116 à **149 lignes**. Ce qui a été gagné, et qui n'était pas dans la version
vérifiée :

- **La chaîne de « tout est permis » est établie**, et elle est plus intéressante que la
  correction de la veille. Le roman donne la phrase **deux fois** : II, VI, p. 77 (le raisonnement,
  rapporté par Mioussov : « tout sera autorisé, même l'anthropophagie ») et V, V, **p. 278**, où
  Ivan la reprend à son compte devant Aliocha (« Soit, “tout est permis” du moment qu'on l'a dit.
  Je ne me rétracte pas »). Sartre, en 1946, ajoute la condition « si Dieu n'existe pas ». Donc :
  la phrase est de Dostoïevski, la condition est de Sartre. La fiche le dit désormais en trois
  lignes et une section dédiée.
- **7ᵉ citation** (p. 278), et le contrôle automatique repasse : **7/7 verbatim, pages exactes**.
- **Biographie étoffée** sur les notices fr et en : funérailles (plus de 60 000 personnes),
  parabole du fils prodigue demandée avant de mourir, traductions de 1843-1844, mort du père
  (apoplexie, 1839), 7ᵉ bataillon de ligne sibérien, noblesse rétablie en avril 1857, séjour
  européen de 1867 à 1871 (Baden-Baden, Genève, *L'Idiot*, Milan, Florence, Dresde, retour le
  8 juillet 1871), Sophia morte à trois mois, Lioubov, Alexeï, *Le Citoyen* en 1873, Académie et
  Société slave en 1877, discours sur Pouchkine de juin 1880.
- **Nouvelle section « Idées clés — développement »** (8 entrées) et section **« La formule “tout
  est permis” — la chaîne exacte »**.
- **Positions et débats** enrichis : pochvennitchestvo, fermeture du *Temps* en mai 1863,
  surveillance policière à vie, antisémitisme du *Journal d'un écrivain* (statut : attesté comme
  fait textuel ; interprétation disputée), lettre à Kovner de 1877.
- **Six fiches de concept** reçoivent le lien retour (Nihilisme, Liberté, Angoisse existentielle,
  Aliénation, Altérité, Vérité) ; l'aliénation de soi du *Double* est ajoutée à la fiche Aliénation.
- **Vladimir_Soloviev** : le lien retour ne dit plus seulement l'amitié — il dit la réserve
  ultérieure sur le nationalisme russe, que la fiche de Soloviev porte déjà par ailleurs.

## 35.4 — Ce qui reste ouvert

- Le **texte russe** n'a pas été consulté : les citations portent sur une traduction, et la fiche
  le dit en tête de la section « Citations marquantes ».
- Le jour exact de la fin de peine et la date du mariage de 1857 : à trancher sur une source
  savante (biographie de Frank ou de Kjetsaa), pas sur une notice.
- Les lectures postérieures (Freud 1928, Lacan, Berdiaev) restent à documenter — notées comme
  telles dans la fiche, pas comme un manque silencieux.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE (7/7)** ; `verify_links` **427 fichiers /
7 841 liens / 0 cassé / 0 fuite / 0 retour manquant / casse exacte** ; `citation_check`
**0 erreur / 0 avertissement** ; `depth_metrics` **0 sous seuil** ; `INDEX.md` **705 l.** ;
couverture œuvre ↔ penseur **97/169 (57 %)**, sans œuvre liée **72**.

**Commits** : `4f518af` (création, partiellement fautive), `2d447cb` (vérification et correction),
`9e2c17a` (approfondissement).
Docs : commit docs séparé.
