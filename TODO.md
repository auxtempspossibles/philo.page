# TODO — Projet Philo

> **Source de vérité** du projet (registre d'avancement). **Pour reprendre le travail : [NOW.md](./NOW.md)**
> — l'état mesuré du jour, puis [PLAN.md](./PLAN.md) pour la file. Les anciennes sections du plan
> sont archivées **une par fichier** dans [`PLAN/`](./PLAN/README.md) (à lire sur demande nominative).
> Structure de référence : [README](./README) · Modèle de fiche : [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE).
>
>
> **Dernière mise à jour : 2026-12-01 (5ᵉ temps)** — **Série S1 close : 12/12. Fiche d'œuvre Parménide.**
> `D_Oeuvres/Parmenide/Parmenide.md` (**80 l.**, commit **`3414ca4`**) — fragments **DK 28 B 1-19**, **5 citations collationnées** sur la traduction **Paul Tannery** (*Pour l'histoire de la science hellène*, Paris, Félix Alcan, 1887, p. 243-246), versionnée dans `.collation/parmenide_tannery_1887.txt`.
> **Le motif « sources secondaires assumées » est tombé, une deuxième fois.** La file le portait depuis octobre pour Parménide ; le primaire est librement collationnable sur Wikisource fr, avec ses ancres `pagenum`. Comme pour Schelling en 1800 : **un avis de faisabilité est une hypothèque, pas un fait**.
> **Tannery n'est pas Diels-Kranz** : la fiche le dit deux fois. Tannery ne donne ni texte critique ni numérotation ; les « fr. » sont éditoriaux. Un passage chevauchant les pages 244-245 a été écarté plutôt que cité de travers.
> **Trois corrections dans `C_Philosophes/Parmenide.md`** : `E_Concepts/Etre` n'est plus « à créer » (il existe, comme `Neant`) ; le lien vers l'œuvre est posé ; une ligne distingue les traductions citées (Simplicius, Sextus, Clément, Plotin) de celles du texte Tannery.
> **Liens de retour** dans Héraclite, Platon, Aristote, Empédocle (exigés par la porte 2) ; `01_Antiquite/periode.md` porte le lien d'œuvre ; `INDEX.md` régénéré.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (8/8)** ; `verify_links` **429 fichiers / 7 875 liens / 0 cassé / 0 fuite / bidirectionnalité OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **708 l.** ; collation **15/15** ; couverture **99/170 (58 %)**, strict **86/170 (50 %)** — Parménide passe de « mention » à « auteur déclaré ».
> **Le worker a refusé d'écrire une erreur du spec** : « Dioclès » comme témoin du poème (c'est un biographe stoïcien, pas un témoin de Parménide). Bonne façon de traiter un spec.
>
> **Dernière mise à jour : 2026-12-01 (4ᵉ temps)** — **S1 se referme sauf Parménide ; état remis d'aplomb après trois sessions de retard.**
> `TODO.md` §Priorités annonçait encore « fait 9/12, reste Bodin, Schelling, Parménide » : **Bodin (24-11) et Schelling (25-11) sont faits depuis**. Corrigé en **11/12, reste 1** — `Parmenide` (DK 28 B 1-19), après avoir reposé la question de l'accès au primaire (Schelling a montré qu'un avis de faisabilité périmé est une hypothèque).
> `NOW.md` portait encore **97/169** et **85/169** dans « File immédiate » alors que le tableau de tête et la mesure du jour disent **97/170** et **85/170** : corrigé.
>
> **Dernière mise à jour : 2026-12-01 (3ᵉ temps)** — **Fiche Maslow : première délégation à l'agent local, et un lot sans PR.**
> `C_Philosophes/Maslow.md` (**99 l.**, commit **`31f3262`**) — premier psychologue humaniste du coffre. Maillage : `06_Xxe_Siecle/periode.md` §V, `E_Concepts/Authenticite`, `E_Concepts/Eudaimonia` ; **`Inconscient` et le courant `Lacan` écartés** (Maslow est anti-freudien : y rattacher sa fiche serait un contresens).
> **Source de collation versionnée** : `.collation/maslow_1943.txt` (**868 l.**, **27** pages repérées `@@PAGE n@@`), le texte intégral de « A Theory of Human Motivation » (*Psychological Review* 50.4, 1943, p. 370-396). Trois citations verbatim, pages **382**, **370**, **393** ; `collation.py check` → 3/3 conforme, 0 page fausse.
> **Ce qui n'a pas été écrit** : « If the only tool you have is a hammer… » — **absente du texte de 1943** (`grep` : 0 occurrence), donc pas citée, pas même « attribuée ».
> **Méthode** : (1) **agent local** (Inkling 2 Mini, MLX 8-bit, 196 k) en **lecture seule**, avec l'inventaire complet du coffre dans son prompt pour qu'il ne puisse pas inventer un lien — il a rendu le placement, les hubs, les hubs à ne pas toucher et les concepts manquants ; (2) **contre-vérification** de ses affirmations contre le texte primaire téléchargé (c'est cette étape qui produit le fichier de collation, pas sa parole) ; (3) **rédaction par un worker `omp`** dans un worktree isolé, spec qui fixe gabarit, source, citations autorisées avec pages et ordre de vérification.
> **Erreur de process, consignée** : le commit a d'abord été poussé sur une **branche + PR #1** alors que la règle est `git push origin main`, un lot = un commit, historique linéaire. Rattrapé par fast-forward (`35e4e3d → 31f3262`), **aucun merge commit**.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (8/8)** ; `verify_links` **428 fichiers / 7 854 liens / 0 cassé / 0 fuite / bidirectionnalité OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **707 l.** ; collation **10/10** ; couverture **97/170 (57 %)**, strict **85/170 (50 %)** — Maslow entre au dénominateur, sans œuvre.
>
> **Dernière mise à jour : 2026-12-01 (2ᵉ temps)** — **La collation devient mécanique : `scripts/collation.py` + 8ᵉ porte de la qualité.**
> **Deux causes distinctes expliquaient les « résultats vides » du 30-11.** (1) **Le provider de recherche est hors service** : `ollama` renvoie `402 Add usage credits` (parfois une page HTML de péage en 200) — `web_search` est inutilisable sans crédits ; `fetch_content` et `curl` fonctionnent et suffisent. (2) **`insource:` ne voit pas un texte transclus** : une page de chapitre Wikisource n'est qu'un `<pages index="…" from=… to=…/>`, donc `insource:"rends mon billet"` donne **0 hit** dans l'espace principal et **2 hits** avec `srnamespace=104` (espace `Page:`). Un 0 résultat n'est pas une preuve d'absence — c'est ce qui a fait écrire « collationnées » sans collation.
> **Ce qui est désormais impossible** : une fiche déclarée dans [`.collation/SOURCES.json`](./.collation/SOURCES.json) doit passer `collation.py check-all` — texte **mot à mot** et **page** de l'édition. Les dumps de source (3 chapitres de Mongault, t. I) sont **versionnés**, donc la collation se rejoue **hors ligne**. C'est la **8ᵉ porte** de `quality_gate.py`.
> **Testé en négatif** : « morale » au lieu de « vertu » → `✗ INTROUVABLE` ; page 250 au lieu de 251 → `✗ PAGE FAUSSE` ; porte fermée, code 1. En positif : Dostoïevski, **7/7 citations conformes**.
> **Docs** : `AGENTS.md` (règle « collationné se prouve » + commande), `VERIFICATION.md` (la recette Wikisource : `srnamespace=104`, ancres `pagenum`, et l'état du provider au 2026-12-01).
>
> **Dernière mise à jour : 2026-12-01** — **Fiche Dostoïevski vérifiée et corrigée : 1 citation inventée, 1 passage découpé, 1 œuvre inexistante, 3 dates fausses.**
> La fiche créée le 30-11 (`4f518af`, `C_Philosophes/Fedor_Dostoevsky.md`, 119 l.) annonçait « 5 citations collationnées sur Mongault » **sans que je les aie retrouvées** : les recherches Wikisource rentraient vides et j'ai néanmoins écrit la fiche. Reprise sur pièces : les pages du texte (Mongault, NRF 1935, t. I) rendues par `action=parse` portent leurs ancres `pagenum`, ce qui donne la page imprimée de chaque citation.
> **Trouvé et corrigé** : (1) une **citation inventée** dans les Idées clés (« rien n'est plus malveillant que la loi ») — supprimée ; (2) « Je préfère garder mes souffrances… » et « C'est ce que je fais… » sont **un seul passage continu** (p. 259), donnés en deux blocs dans l'ordre inverse ; (3) l'œuvre « *Lettres d'un écrivain russe* » (1873-1880) **n'existe pas** ; (4) trois titres français faux (*Notes de sous-sol* → *Les Carnets du sous-sol* ; *Le Jeune* → *L'Adolescent* ; *Carnets d'un écrivain* → *Journal d'un écrivain*) ; (5) trois dates fausses (verdict du **19 décembre** 1849 et non « 16 novembre » ; carrière littéraire **1844**, démission du service **1859**, non « 1846 » ; retour de Sibérie **1859**, non « 1856 »).
> **Ajouté** : **6 citations** avec page imprimée (p. 77, 78, 251, 259, 270, 272) et un **contrôle automatique** de collation (extraction des blocs `> « … »`, normalisation, recherche de chaîne dans la page, comparaison de page) → **6/6 verbatim**. Et la **source réelle** de « tout est permis » : Livre II, ch. VI, **p. 77**, propos d'Ivan rapportés par Mioussov — « tout sera autorisé, même l'anthropophagie ».
> **Fichier renommé** `Fedor_Dostoevsky.md` → `Fiodor_Dostoievski.md` (convention française du coffre, cf. `Leon_Tolstoi`), 4 fiches et la période réalignées. Fiche : **116 l.** ; `INDEX.md` **705 l.**
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (7/7)** ; `verify_links` **427 fichiers / 7 841 liens / 0 cassé / 0 fuite** ; `--bidirectional` OK ; citations 0/0 ; profondeur 0 ; `INDEX.md` à jour. **Commits `2d447cb` et `9e2c17a`.**
> **Leçon à retenir** : « collationné » écrit sans collation est un mensonge de méthode, pas une approximation. Une fiche peut être juste et malhonnête — les cinq citations se sont révélées verbatim, mais je ne le savais pas en les écrivant.
> **Approfondissement (`9e2c17a`, 2026-12-01)** — la fiche passe de 116 à **149 l.** : chaîne de « tout est permis » établie (II, VI, **p. 77** → V, V, **p. 278** → Sartre 1946, qui seul ajoute « si Dieu n'existe pas ») ; **7ᵉ citation** (p. 278), contrôle automatique **7/7 verbatim** ; biographie étoffée (funérailles, parabole du fils prodigue, traductions 1843-1844, 7ᵉ bataillon sibérien, Europe 1867-1871, *Le Citoyen*, discours sur Pouchkine, antisémitisme du *Journal* marqué comme fait textuel disputé) ; section « Idées clés — développement » ; **6 fiches de concept** dotées du lien retour (Nihilisme, Liberté, Angoisse existentielle, Aliénation, Altérité, Vérité) ; lien Soloviev précisé (réserve sur le nationalisme russe).
>
> **Dernière mise à jour : 2026-11-30** — **Fiche Fedor Dostoevsky créée (17ᵉ session) — 144ᵉ penseur de `C_Philosophes/`.**
> `C_Philosophes/Fedor_Dostoevsky.md` (**119 l.**) — biographie 1821-1881 (Sibérie 1849-1854, mariages 1857 et 1867, 4 enfants dont Lyubov), **16 œuvres majeures**, **10 idées clés**, **5 citations collationnées** sur la traduction Mongault (Livre V, ch. 4-5 : *La Révolte* et *Le Grand Inquisiteur*).
> **Maillage posé** : `05_XIXe_Siecle/periode.md` §X (ligne + checklist `[x]`) ; Sartre (2 passages + footer), Camus, Vladimir_Soloviev — tous les passages « Dostoïevski » retournés en liens. **8 concepts** reliés (Angoisse, Angoisse existentielle, Libre arbitre, Liberté, Nihilisme, Authenticité, Mort, Conscience) + 2 disciplines (Littérature, Éthique).
> **Le point de fond** : la formule « Tout est permis si Dieu n'existe pas » est une **contraction** d'un passage plus long (Livre II, Mioussov rapporte les paroles d'Ivan ; les termes centraux sont l'immortalité et la loi morale, pas Dieu seul) — consigné dans la fiche de Dostoïevski, qui complète le « reprise de Sartre » déjà cité dans la fiche de Sartre.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (7/7)** ; `verify_links` **427 fichiers / 7 831 liens / 0 cassé / 0 fuite / bidirectionnalité OK** ; `citation_check` 0/0 ; `depth_metrics` 0 sous seuil ; `INDEX.md` régénéré à **705 l.** ; couverture œuvre ↔ penseur **97/169 (57 %)** (sans œuvre liée : 72). **Commit `4f518af`.**
> **Suite** : S1, dernière œuvre — `Parmenide` (fragments DK 28 B 1-19) ? ; creusements `Malebranche` (86 l.) et `Xenophon` (85 l.) ; arbitrage « la porte affiche les deux couvertures ».

> **Dernière mise à jour : 2026-11-25** — **Fiche d'œuvre *Système de l'idéalisme transcendantal* (F. W. J. Schelling, 1800) créée — série S1 : 11ᵉ œuvre sur 12.**
> `D_Oeuvres/System_des_transzendentalen_Idealismus_Schelling/System_des_transzendentalen_Idealismus_Schelling.md` (**378 l.**), *System des transcendentalen Idealismus*, **Tübingen, J. G. Cotta, 1800** — exemplaire **Bayer. Staatsbibliothek** numérisé par Google, diffusé par Internet Archive (`bub_gb_pNcAAAAAcAAJ_2`, **516 pages, CC-PD-M**). **19 citations collationnées mot à mot**, chacune relue **sur l'image de la page**, le folio lu sur l'image.
> **Résultat de fond** : le motif que portait la file — « Schelling (de) et Parmenide (grec), **sources secondaires assumées**, le primaire n'étant pas librement collationnable » — était **faux pour Schelling** : l'édition originale est libre et collationnable page à page. La fiche est donc faite **sur le primaire** ; le précédent « Feuerbach 0/6 » (§18.5.1 de `PLAN/18`) ne s'y applique pas. **Leçon consignée** : un avis de faisabilité vieux de six semaines dans une file est une hypothèque, pas un fait — le remesurer (règle 6, appliquée ici à un *diagnostic* et non à un compteur).
> **Méthode — mapping des folios établi puis vérifié** : `page imprimée = fichier − 21`, contrôlé sur **29 feuillets lus sur l'image**, dont les six titres de section (f. 1, 24, 63, 80, 322, 445, 452), la note finale (f. 479) et la dernière page du corps (f. 485). La table automatique `page_numbers.json` (483 folios arabes) était cohérente avec ce décalage mais n'a jamais servi de source de citation.
> **Pièges majeurs** : (1) **le f. 462 manque à la numérisation** — la séquence passe de `…_0482.jp2` (f. 461) à `…_0483.jp2` (**f. 463**) ; aucune citation n'en dépend, le trou est écrit dans la fiche pour qu'on ne le « retrouve » pas. (2) **L'OCR Google de Fraktur n'est pas un texte** : il lit `Willen` pour `Wissen` et rend méconnaissable ⟨ß⟩ vs ⟨ſs⟩ ; il n'a servi qu'à **localiser**, et les points de graphie qui portent le sens (*transscendentale* avec **tréma** au f. 475, *mus* pour *muss* aux f. 444 et 484 — fautes d'impression **recopiées telles quelles** —, *intellectuell* et non *intellektuell* au f. 51) ont été tranchés sur des **rogages en résolution native** (2 500 px).
> **Correspondance d'éditions** (la précaution utile ici) : la littérature cite les *Sämmtliche Werke* (SW), pas l'originale (OA). Contrôlé **sur un seul point** : la table de folios de la réimpression du **Bd. 3** (Cotta 1858, IA `11916770`) donne **627** à la page du double *organon*/*document*, ce qui reproduit exactement la citation de la SEP (« SW I/3, p. 627 ») et correspond à notre **f. 475** → décalage **OA + 152 = SW**, non vérifié comme constant et écrit comme tel dans la fiche. SW = 1ʳᵉ Abteilung 10 vol. + 2ᵉ Abteilung 4 vol., Stuttgart/Augsburg 1856-1861 (éd. K. F. A. Schelling) ; remaniement M. Schröter, Munich, 1927 ss.
> **Fact-check de citations** : « L'art est l'organon de la philosophie », donné sans référence par la fiche de l'auteur, est **réducteur** — la formule collationnée porte « die Kunst das einzige wahre und ewige **Organon zugleich und Document** der Philosophie » (f. 475) : le second terme (l'art **laisse une trace** que la philosophie ne peut représenter extérieurement) est ce qui fait l'argument du livre VI. La formule collationnée remplace l'abrégée dans `C_Philosophes/Schelling.md`. **Négatif** : « La nature est l'esprit visible, l'esprit la nature invisible » n'a **aucune occurrence** dans les 485 feuillets du *System* — elle n'est pas chargée sur cette œuvre, et l'attribution existante passe au statut *attribuée*, comme « Le monde est le miroir de l'absolu » et « Le mal est la condition de la liberté » (non collationnées).
> **Structure relevée sur l'image** : *Einleitung* puis **six** *Hauptabschnitte* (I « Vom Princip des transcendentalen Idealismus » f. 24 · II « Allgemeine Deduction » f. 63 · III « System der theoretischen Philosophie » f. 80, avec les trois *Epochen* ouvrant aux f. 100 / 193 / 277 · IV « practischen Philosophie » f. 322 · V « Teleologie » f. 445 · VI « Deduction eines allgemeinen Organs der Philosophie, oder: Hauptsätze der Philosophie der Kunst » f. 452), plus l'*Allgemeine Anmerkung zu dem ganzen System* (f. 479).
> **Maillage** : retour dans la fiche de l'auteur (tableau des œuvres, ligne « fiche détaillée », Hubs) ; **7 concepts** reliés avec leurs loci (Intuition, Das_absolute_Ich, Tathandlung, Inconscient, Teleologie, Nature, Liberte) ; **2 disciplines** (Esthetique — qui n'avait **aucune** ligne Schelling — et Epistemologie) ; le **courant** Idéalisme allemand (ligne 1800 de son tableau) ; **4 réciprocités de penseurs** imposées par le garde-fou (Fichte, Hegel, Kant, Bergson), chacune disant **pourquoi**. Aucun faux positif de couverture ajouté.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (7/7)** ; `verify_links` **426 fichiers / 7 806 liens / 0 cassé / 0 fuite** ; `--bidirectional` **OK** ; profondeur 0 sous seuil ; citations 0/0 ; artefacts 0 ; `build_index --check` à jour (**703 l.**) ; couverture œuvre ↔ penseur **96/168 → 97/168 (57 %)**, dont les **3 mêmes faux positifs** (réelle **94/168, 56 %**) ; **94** fiches d'œuvre ; **104** concepts ; **71** penseurs sans œuvre. **Commit `eda589f`, poussé.**
> **Docs, même jour (2ᵉ temps)** — **reprise de la documentation, avec deux chiffres faux tombés.** (1) `README.md` portait encore « **92 œuvres** » et un « État de qualité (remesuré le 2026-11-06) » : table ramenée aux mesures du jour (**426 fichiers / 7 806 liens / INDEX 703 l. / 94 œuvres / 152 penseurs**), checklist A7 recalculée (**14** penseurs sur 152 sous 85 l. ; concepts ≥ 40 l. **93 %** (97/104) ; œuvres ≥ 70 l. **99 %** (93/94)), ordre de lecture aligné sur `NOW → AGENTS → PLAN` (le lien « `PLAN.md` §3 » pointe `PLAN/03_conventions_liens.md`). (2) **« 3 faux positifs »**, répété dans quatre docs, n'était que le **solde de la fiche Bruno** : mesuré par le nouveau `scripts/coverage_authors.py`, l'écart est de **12** penseurs comptés sur simple **mention** (Fourier, Proudhon, Owen, Renouvier, Peirce, Rorty, Arendt, Newton, Thalès, Ficin, Nicolas de Cues, Parménide) — la couverture **au sens strict** (auteur **déclaré** par une fiche d'œuvre) est **85/168 (50 %)**. **Anselme** et **Engels** en sont exclus : ils sont **déclarés co-auteurs** par les fiches qui les lient. Ajouté aussi : `scripts/ia_page.py` (extraire **une page** d'un imprimé Internet Archive par requêtes `Range`, sans télécharger le volume) — la voie qui a rendu Schelling collationnable ; éprouvé sur `bub_gb_pNcAAAAAcAAJ_2` p. 0040 → f. 19. Pièges consignés dans l'aide du script : **HEAD sur `/download/<id>/<f>.zip` répond 404** sur les miroirs (passer par `/metadata` et sonder la taille par `Range: bytes=0-0`), et ffmpeg ne décode pas JP2 → `sips`.
> **Vérification du lot (même jour, après coup)** — la fiche et les docs relues à la demande : **trois erreurs factuelles corrigées**, toutes de mon fait. (1) « le f. 462 manque à la numérisation » était **faux** : écart entre l'index **0-based** de `page_numbers.json` et les noms de fichiers **1-based** ; neuf lectures de folios imprimés répartis dans le volume donnent un décalage **constant** (jp2 − 21) et **aucun trou**. (2) « l'imprimé porte *mus* pour *muss*, faute du compositeur » (f. 444 et 484) était **faux** : les deux pages portent « **muſs** » — un mot de trois lettres lu à 1 800 px invente une faute ; vérifié mot à mot en natif. (3) Les « §2, f. 1 » confondaient les **n° d'items** (1., 2.) avec les **§** : ce sont « §1, n° 1 » et « §1, n° 2 ». Deux compteurs de docs corrigés au passage : `coverage_authors.py` arrondissait (58 %) là où la porte tronque (57 %) — aligné, d'où **85/168 = 50 %** (et non 51 %) dans les huit docs qui le portaient ; `PLAN/` compte **34** fichiers de section (§0 + §1→§33), non 33. Détail : [`PLAN/33`](./PLAN/33_oeuvre_Schelling_System.md) §33.9 ; pièges réécrits dans `VERIFICATION.md`.
> **Suite** : S1, **dernière œuvre** — `Parmenide` (fragments DK 28 B 1-19, grec) : **reposer d'abord la question de l'accès au primaire** (le motif « secondaire assumé » vient de tomber pour Schelling), et rappeler que Parmenide compte aujourd'hui comme **faux positif** via la fiche Bruno — la vraie fiche doit **remplacer** ce comptage. Détail : [`PLAN/33_oeuvre_Schelling_System.md`](./PLAN/33_oeuvre_Schelling_System.md).
>
> **Dernière mise à jour : 2026-11-24 (docs, 2ᵉ temps)** — **restructuration « lecture par
> section ».** La reprise coûtait la lecture de `PLAN.md` (136 100 o, journal de 33 § empilées
> depuis le 05-11, sans sommaire ni numérotation stable). Créé **`NOW.md`** (3 030 o, état mesuré
> du jour, point de reprise) ; réduit **`PLAN.md`** à la file vivante (**3 751 o**, ×36 plus
> léger) ; extrait les **33 sections** dans **`PLAN/NN_*.md`** (une § = un fichier, texte
> inchangé, index dans `PLAN/README.md`) ; `AGENTS.md` renumérote l'ordre de lecture 1→8 et
> inscrit la règle « **une session = un fichier, jamais une § dans `PLAN.md`** ». **Reprise
> = NOW + AGENTS + PLAN ≈ 20 Ko** contre ~148 Ko. Effet de bord traité : `artifact_check` et
> `citation_check` parcouraient `PLAN/` et `NOW.md` comme du contenu (faux positifs de
> méta-texte : les tics `hmm`/`???` *nommés* dans `PLAN/17`, une citation *rapportée* dans
> `PLAN/20`) → exclusions `SKIP_DIRS += PLAN`, `DOCS += NOW/JOURNAL/VERIFICATION/AGENTS` ;
> **compteurs de référence inchangés** (425 fichiers / 7 762 liens ; couverture 96/168 ;
> profondeur 0). `quality_gate.py` → **PORTE OUVERTE** (7/7, rejouée + scripts isolés).
> Détail : [`PLAN/32_docs_AGENTS_injection.md`](./PLAN/32_docs_AGENTS_injection.md).
>
> Dernière mise à jour : **2026-11-24** — **Fiche d'œuvre *Les Six Livres de la République* (Jean Bodin, 1576) créée.**
> La série S1 s'est poursuivi par une œuvre : `D_Oeuvres/Jean_Bodin/Jean_Bodin.md` (**161 l.**), *Les Six Livres de la République* —
> **1re édition française, Paris, Jacques du Puys, 1576** (exemplaire BnF **Gallica `btv1b86268103`**, réhôté par Internet Archive
> `LesSixLivresDeLaRpublique` et Wikimedia Commons). **12 citations collationnées mot à mot**, chacune relue **sur l'image de la
> page**, chaque folio lu sur l'image. **Méthode** : la transcription Wikisource (500 pages `Page:`) est de **niveau 1** (467 sur 500 non
> proofread) et **mêle une orthographe modernisée** (préface et Sommaire en français moderne) : elle a servi à **localiser** les passages,
> jamais à les collationner ; la **Table des matières** finale (f. 761-780, ~2 700 entrées paginées) a servi d'instrument de navigation.
> **Piège majeur** : la pagination imprimée de cet exemplaire est **discontinue** — six pages portent un folio qui ne suit pas la suite, deux
> cas vérifiés sur l'image (le scan 134 porte le folio « 115 » pour un texte que l'index renvoie à la p. 134 ; les scans 290-291 portent les
> folios « 258-259 », insérés entre les p. 268 et 273) : tout folio doit être lu sur l'image. **Correction** : la fiche de l'auteur citait la
> définition de la souveraineté en « livre I, ch. 1 » — elle est au **livre I, ch. IX, f. 125** (les éditions tardives la citent en « I, 8 »,
> d'après SEP/McRae 1962) ; le livre I de 1576 compte **11 chapitres**, les éditions tardives 10. **Structure** : 6 livres et 39 chapitres relevés
> sur le **Sommaire imprimé** ; les divisions sont données par les **titres courants** (au verso « DE LA REPVBLIQVE », au recto « LIVRE PREMIER. »,
> « LIVRE SECOND. », …). **Maillage** : retour dans la fiche de l'auteur ; **5 concepts** (`Souverainete`, `Justice`, `Raison_dEtat`, `Liberte`,
> `Nature` — retours posés) ; **2 courants** (Philosophie_Politique, Humanisme) ; **2 disciplines** (Philosophie_Politique, Epistemologie) ; la
> période (03_Renaissance) ; **4 réciprocités de penseurs** imposées par le garde-fou (Machiavel, Hobbes, Montesquieu, Rousseau — posées dans
> leurs fiches ; **aucun faux positif de couverture** ajouté, ces quatre penseurs ayant déjà une œuvre). **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` **425 fichiers / 7 756 liens / 0 cassé / 0 fuite** ;
`--bidirectional` **OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `build_index --check` à jour (**702 l.**) ;
couverture œuvre ↔ penseur **96/168 (57 %)** — dont les **3 faux positifs** déjà connus (couverture réelle
**93/168 (55 %)**) ; **93** œuvres ; **104** concepts.
> **Suite** : série S1, **2 œuvres restantes** — `Schelling` (allemand), `Parmenide` (fragments grecs), à traiter par sources secondaires assumées.
> Dernière mise à jour : **2026-11-24 (docs)** — **`AGENTS.md` allégé : le journal est sorti vers `JOURNAL.md`.**
> Le fichier pesait 73 605 o pour un budget d'injection de 65 536 o : 11,5 % étaient tronqués à
> chaque tour, à cause des 13 blocs « ▶ Reprise » empilés depuis le 06-11. `AGENTS.md` est ramené
> à **10 742 o / 162 l.** (règles, ordre de lecture, commandes, conventions, pièges connus, état
> actuel) ; les 13 blocs, l'archive du 28-10 et les sections de septembre sont repris **mot pour
> mot** dans [`JOURNAL.md`](./JOURNAL.md) (65 455 o, 743 lignes vérifiées présentes). Aucun fait
> modifié sur le fond.
> **Les compteurs de ce bloc sont périmés** (mesurés avant le commit Bodin de la même journée) : **425 fichiers /
> 7 756 liens**, couverture **96/168 (57 %)** — dont 3 faux positifs, réelle **93/168 (55 %)** —
> **93** œuvres. Détail : [PLAN](./PLAN) §32. Même défaut encore ouvert : ce `TODO.md` empile les
> blocs « Dernière mise à jour » ; la cure (registre court + historique vers `JOURNAL.md`) reste à
> faire.
> Dernière mise à jour : **2026-11-18** — **Hannah Arendt : citation de *La Vie de l'esprit* collationnée ; notice de l'œuvre corrigée.**
> La citation virale « The sad truth of the matter… » a été collationnée mot à mot sur l'édition
> en un volume de *The Life of the Mind* (Harcourt Brace Jovanovich) : **chap. III (« What Makes Us
> Think? »), § 18 (« The two-in-one »), p. 180** — la phrase y est **entre parenthèses** et le point
> tombe à l'intérieur ; la référence qui circule (« 3ᵉ partie, chap. 18 ») confond chapitre et section.
> La fiche [`C_Philosophes/Hannah_Arendt.md`](./C_Philosophes/Hannah_Arendt.md) passe de **87 à
> 108 l.** : section « La Vie de l'esprit : un livre interrompu » (Gifford Lectures 1973-1974, plan
> en deux volumes, mort du 4 décembre 1975, page de titre « Part III » et ses deux épigraphes —
> Lucain et Goethe — retrouvée dans la machine à écrire, édition de Mary McCarthy), idée 11 « le
> deux-en-un », **3 citations collationnées** (p. 4, 180, 185) et 2 notes de lecture (la parenthèse ;
> la question de la neutralité).
> **Correction** : la table des œuvres annonçait « Pensée, volonté, jugement » — le *Jugement* n'a
> **jamais été écrit** ; la divergence 1977/1978 sur les deux volumes est signalée, non tranchée.
> **Effet de bord** : `E_Concepts/Conscience` reçoit Arendt (« la conscience comme savoir avec soi »)
> et la réciproque est posée dans la fiche.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 424 fichiers / 7 725 liens / 0 cassé ;
> profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` à jour (**701 l.**) ; couverture
> œuvre ↔ penseur **95/168 (56 %)**.
> Dernière mise à jour : **2026-11-16** — **Fiche d'œuvre *Dialoghi metafisici* (Giordano Bruno, 1584) créée.**
> Les trois dialogues métaphysiques de Bruno (*La cena de le ceneri*, *De la causa, principio e uno*,
> *De l'infinito, universo e mondi*) forment le volume des *Dialoghi metafisici* ; la fiche de l'auteur
> renvoyait à ces trois ouvrages sans qu'aucune fiche d'œuvre n'existe. Création de
> [`D_Oeuvres/Giordano_Bruno/Giordano_Bruno.md`](./D_Oeuvres/Giordano_Bruno/Giordano_Bruno.md)
> (**141 l.**) : **16 citations collationnées mot à mot** sur l'**exemplaire imprimé** de l'édition
> **Giovanni Gentile**, *Dialoghi metafisici*, *Opere italiane* I, Bari, Laterza, **1925**
> (2ᵉ édition revue et augmentée), numérisé par Internet Archive (`bruno-dialoghi-metafisici`,
> 448 feuilles) et retranscrit sur Wikisource italien. **Pagination imprimée = scan − 22**, établie
> par **trois sources concordantes** (pagelist de l'`Indice:` ; `scandata.xml` d'IA, **420/420** ;
> folio transcrit en tête de page), puis **vérifiée sur l'image pour chacune des 16 pages citées**.
> **Méthode** : la transcription de Wikisource est de **niveau 1** (non proofread) et porte des
> défauts que seul l'imprimé corrige — « si » → « **sii** » (p. 100), virgule parasite (p. 204),
> « **il** spacio » → « **lo** spacio » (p. 338, **erreur reprise dans la fiche de l'auteur et
> corrigée le même jour**) — et accentue systématiquement « piú », « puó » pour « più », « può ».
> Une citation **chevauche une charnière de page** (p. 269→270).
> **Maillage** : retour dans la fiche de Bruno ; 6 concepts (`Apeiron`, `Moteur_immobile`,
> `Causalite`, `Les_quatre_causes`, `Matiere`, `Espace` — retours posés) ; 2 disciplines
> (Métaphysique, Ontologie) ; 2 courants (Humanisme, Science) ; la période (03_Renaissance).
> **Effet de bord** : les mentions de Cues, Ficin et Parménide dans la fiche d'œuvre ont imposé
> 3 réciproques — et **3 faux positifs de couverture** (aucun n'a d'œuvre propre) : le compteur
> passe à **95/168** alors que la couverture réelle est **92/168 (55 %)**.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 424 fichiers / 7 721 liens / 0 cassé ;
> bidirectionnalité **OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **701 l.** ;
> couverture œuvre ↔ penseur **95/168 (56 %)** — dont 3 faux positifs.
> **Suite** : série S1, **3 œuvres restantes** — `Jean_Bodin`, `Schelling`, `Parmenide`.
> Dernière mise à jour : **2026-11-15** — **Fiche d'œuvre *L'Essence du christianisme* (Feuerbach, 1841) créée puis fusionnée.**
> Feuerbach (1804-1872) était le penseur le plus cité de la file S1 encore sans œuvre : sa fiche
> renvoie à *Essence* sans qu'aucune fiche d'œuvre n'existe. Création de
> [`D_Oeuvres/Essence_du_christianisme_Feuerbach/Essence_du_christianisme_Feuerbach.md`](./D_Oeuvres/Essence_du_christianisme_Feuerbach/Essence_du_christianisme_Feuerbach.md)
> (**148 l.**) : **22 citations collationnées mot à mot** sur l'édition française de **1864**
> (Paris, Librairie internationale, trad. **Joseph Roy**, « avec autorisation de l'auteur »),
> numérisée par Wikisource et transcrite en **proofread de niveau 4** (407 pages de scan) : la
> **pagination** (Préface p. I-XIX, Introduction p. 21-58, 1ʳᵉ partie p. 59-224, 2ᵉ partie p. 225-320,
> Notes p. 321-396) est relevée sur les en-têtes de page, et les **28 chapitres** avec leurs cotes.
> **Fusion** : une session concurrente avait créé sa propre fiche du même ouvrage, collatée sur la
> **même source** (offset `folio = scan − 11`) — les deux versions ont été **fusionnées en une seule
> fiche à 22 citations** (15 + 7 uniques), structure complète et postérité sourcée SEP conservées.
> Les 22 citations ont été **revérifiées mot à mot** après fusion : **22/22 présentes une seule
> fois**, dont deux qui chevauchent une charnière de page (p. 29→30 et p. 59→60).
> **Maillage** : 4 liens penseurs (Feuerbach, Marx, Engels, Hegel — retours posés dans les 4
> fiches), 6 concepts (`Aliénation`, `Conscience`, `Matière`, `Idée`, `Mystère`, `Histoire` — retours
> posés), 4 disciplines, 1 période, 1 courant. Postérité sourcée SEP (« Ludwig Feuerbach », Gooch,
> rév. 2023-09-20).
> **Trouvaille** : la Préface porte p. XIV « La religion est le rêve de l'esprit humain » — l'exact
> pendant français de la citation allemande que la fiche de l'auteur donnait comme attestée.
> **Divergence signalée** : l'édition française ajoute au texte allemand de 1841 la Préface de la
> seconde édition (1843) et les Notes finales ; les cotes sont celles de l'exemplaire français. Le
> **titre du ch. XIII est tronqué dans l'imprimé** (« LE MYSTÈRE DE LA PREMIÈRE ») — cité tel quel.
> **Effet de bord traité** : le lien vers `E_Concepts/Idee/Idee` a porté le concept à 8 citations
> (cible 30 → 45 l.) ; la fiche a été complétée de **35 à 57 l.** (cinquième sens de l'Idée).
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 423 fichiers / 7 688 liens / 0 cassé ;
> profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **700 l.** ; couverture œuvre ↔ penseur
> **91/168 (54 %)** — 77 penseurs sans œuvre. Compteurs README corrigés (91 œuvres ;
> 152 fiches de penseur (143 + 9) ; 423 fichiers ; 7 688 liens ; 700 l. d'INDEX ; 91/168).
> **Suite** : série S1, **4 œuvres restantes** — `Giordano_Bruno`, `Jean_Bodin`, `Schelling`,
> `Parmenide`.
> Dernière mise à jour : **2026-11-14** — **Fiche d'œuvre *The Road to Serfdom* créée (`D_Oeuvres/Road_to_Serfdom_Hayek/Road_to_Serfdom_Hayek.md`, 214 l.).**
> 2ᵉ lot de la journée, après la fiche Hayek. **16 citations collationnées mot à mot** sur la
> **1re édition Routledge de 1944** (fac-similé Internet Archive `in.ernet.dli.2015.97402`,
> 190 pages) : Préface p. v-vi, ch. I p. 9, II p. 19, III p. 30 n. 1, IV p. 36, V p. 43, VI p. 54,
> VII p. 75, VIII p. 84 n. 1, IX p. 90, X p. 101, XI p. 114, XII p. 125, XV p. 165, Conclusion
> p. 177 — **chaque page relue sur l'image**. **Piège majeur** : le décalage scan → page imprimée
> vaut 9 jusqu'à la p. ~154 puis 7 après la p. ~163 (deux feuilles manquent dans la
> numérisation) — l'affirmation « décalage constant » de la fiche Hayek est **corrigée dans les
> deux fiches** ; l'OCR du sommaire donnait « 33 » pour le ch. IV, l'image imprimée donne
> **32**. **Vérifié aussi** : page de titre (première publication mars 1944, dédicace « To the
> Socialists of All Parties ») et signature de la Préface (décembre 1943, LSE). **Maillage** :
> 5 réciprocités de penseurs exigées par le garde-fou (Mill, Dewey, Spencer, Rawls, Marx) ;
> 4 concepts enrichis (Justice, Liberté, Connaissance, Pouvoir). **Mesures** : `quality_gate.py`
> → **PORTE OUVERTE** ; 423 fichiers / 7 680 liens / 0 cassé ; bidirectionnalité **OK** ;
> profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **700 l.** ; couverture œuvre ↔ penseur
> **91/168 (54 %)** — Hayek était déjà compté par un faux positif (lien depuis *First Principles*),
> il a désormais une œuvre réelle ; œuvres 90 → **91**.
> **Suite** : **Mises**, toujours absent — l'école autrichienne reste un trou structurel ; restent
> les 4 œuvres de S1 (`Giordano_Bruno`, `Jean_Bodin`, `Schelling`, `Parmenide`).
> Dernière mise à jour : **2026-11-14** — **Fiche Friedrich Hayek créée (`C_Philosophes/Friedrich_Hayek.md`, 122 l.).**
> Hayek était **absent du coffre** — 5 mentions en passing dans 4 fichiers, aucune fiche, aucune
> entrée d'`INDEX.md`. **9 citations collationnées mot à mot** : *The Road to Serfdom* (1944, éd.
> Routledge, **7 passages** : p. 19, 30 n. 1, 36, 37, 54, 75, 84 n. 1 — chaque page relue sur
> l'image du fac-similé, offset *page imprimée = page du scan − 9*) et « The Use of Knowledge in
> Society » (*AER* 35/4, 1945, **2 passages** : p. 519 et 526) ; **1 reproduite par source
> secondaire** (le « cheval de Troie », *Law, Legislation and Liberty* vol. 2, 1976, p. 136, via
> Johnston 1997 p. 82 et Sowell 2007 p. 149). **Divergence signalée** : Hayek écrit « the
> *aspiration* for social justice » ; la formule virale dit « the *concept* of 'social justice' ».
> **Effet de bord traité** : la filiation **Spencer → Hayek** reste au statut « rapporté » —
> 0 mention de Spencer dans les deux textes collationnés — et le lien est désormais sourcé des
> deux côtés. **Maillage** : 6 hubs + 3 concepts, **retours exigés posés dans les 9** ; 5
> réciprocités de penseurs (Mill, Spencer, Rawls, Dewey, Marx). **Mesures** : `quality_gate.py` →
> **PORTE OUVERTE** ; 422 fichiers / 7 645 liens / 0 cassé ; bidirectionnalité **OK** ; profondeur 0 ;
> citations 0/0 ; artefacts 0 ; `INDEX.md` **699 l.** ; couverture œuvre ↔ penseur **91/168 (54 %)**.
> **Suite** : la fiche d'œuvre ***The Road to Serfdom*** (1944) — texte **intégralement libre**, donc
> collationnable — et **Mises**, toujours absent : l'école autrichienne reste un trou structurel.
> Dernière mise à jour : **2026-11-14** — **Deux fiches d'œuvre créées + fiche Edward S. Herman.**
> Les deux chantiers ouverts par la session précédente (S1 « *L'Essence du christianisme* » et la
> boucle Chomsky) sont livrés : `D_Oeuvres/Essence_du_christianisme_Feuerbach/` (117 l., **12
> citations collationnées mot à mot** sur la **traduction française de 1864** — Joseph Roy, A.
> Lacroix, Verboeckhoven & Cie, Paris ; fac-similé Internet Archive de 407 pages, **pagination
> imprimée vérifiée** par offset constant *page imprimée = page du fac-similé − 11*) ;
> `D_Oeuvres/Syntactic_Structures_Chomsky/` (115 l., **10 citations** : 2 déjà collationnées sur le
> texte primaire, 8 relevées sur la **couche texte de la 2e éd. Mouton de Gruyter 2002**, dont la
> pagination des chapitres est celle de 1957 — offset folio = page PDF − 17, vérifié sur 9 pages) ;
> et `F_Auteurs_Contemporains/Edward_S_Herman.md` (9ᵉ auteur contemporain, **6 citations
> collationnées** sur « The Propaganda Model Revisited », 1994/reedition 2020, + 1 reproduite).
> **Divergence corrigée** : Herman est né en **1925** et mort en **2017** (Wharton, Pennsylvanie) —
> la date « 1938-2020 » qui circule dans les résumés est fausse. **Maillage** : retours exigés posés
> dans `Feuerbach`, `Karl_Marx`, `Friedrich_Engels` (œuvre Feuerbach) et `Noam_Chomsky` (Chomsky ↔
> Herman, réciprocité) ; `Langage` liste *Syntactic Structures* ; périodes 05 et 07 complétées.
> **Effet de bord traité** : la mention « aucune fiche d'œuvre » de `Noam_Chomsky.md` est remplacée
> par la liste des œuvres restantes. **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 421
> fichiers / 7 608 liens / 0 cassé ; bidirectionnalité **OK** ; profondeur 0 ; citations 0/0 ;
> artefacts 0 ; `INDEX.md` **697 l.** ; couverture œuvre ↔ penseur **90/167 (53 %)**.
> **Suite** : `Manufacturing Consent` (1988) — texte non librement accessible et débat
> Srebrenica/Rwanda à expliciter ; restent 4 œuvres de S1 (`Giordano_Bruno`, `Jean_Bodin`,
> `Schelling`, `Parmenide`) et les 4 creusements restants (`Malebranche` 86 l., `Nicolas_de_Cues`
> 91 l., `Xenophon` 85 l., `Robert_Owen` 88 l., inchangés depuis septembre).
> Dernière mise à jour : **2026-11-14** — **Fiche Noam Chomsky créée (`10192da`, `C_Philosophes/Noam_Chomsky.md`, 130 l.).**
> Chomsky (1928-) était le **seul absent** du « top 20 des philosophes » de Charles Murray reproduit
> dans une image : 19 des 20 noms avaient déjà leur fiche (Bouddha, Shankara et Confucius vivant dans
> `A_Grege_Traditions/`). Une seule mention de son nom existait dans le coffre, dans `Foucault`
> (le débat de 1971). **9 citations collationnées** (*Syntactic Structures*, Mouton 1957, ch. 2,
> § 2.3, p. 15, deux passages ; « A Review of B. F. Skinner's *Verbal Behavior* », *Language* 35/1,
> 1959 ; *The Responsibility of Intellectuals*, *NYRB*, 1967 ; « Notes on Anarchism », 1970 ; débat
> Foucault, 22 octobre 1971, deux passages ; préface à Faurisson, 1980 ; « What Makes Mainstream
> Media Mainstream », 1997) + **1 reproduite par l'IEP** (Berwick & Chomsky 2016). **Maillage** :
> **6 hubs** (06, Philosophie analytique, Philosophie du langage, Logique, Philosophie de l'esprit,
> Philosophie politique) et **4 concepts** (Langage, Idée innée, Tabula rasa, Liberté) ; **10 liens
> penseurs** (Descartes, Leibniz, Platon, Locke, Foucault, Marx, Proudhon, Rousseau, Russell, Dewey).
> **Effet de bord traité** : `E_Concepts/Tabula_Rasa.md` portait un corps corrompu par de la
> traduction automatique (« l 'image », « des gifts », « Les pending », « hoses-activement », titre
> « Voir aussi » dupliqué) — corps réécrit en français (51 → 53 l.), sans changer la thèse, et lien
> Chomsky ajouté. **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 418 fichiers / 7 542 liens /
> 0 cassé ; bidirectionnalité **OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md`
> **693 l.** ; couverture œuvre ↔ penseur **88/166 (53 %)**. Compteurs README corrigés (149→150
> penseurs ; 141→142 ; 417→418 fichiers ; 7 499→7 542 liens ; 691→693 l. d'INDEX ; 88/165→88/166).
> **Suite** : fiche d'œuvre *Syntactic Structures* (1957) ou *Manufacturing Consent* (1988, avec
> E. S. Herman).
> Dernière mise à jour : **2026-11-13** — **Fiche d'œuvre *Le Pragmatisme* (James, 1907) créée.**
> William James (1842-1910) était le dernier auteur majeur de la série S1 encore sans œuvre : sa
> fiche ne pointait que vers *Démocratie et éducation* (Dewey). Création de
> [`D_Oeuvres/Pragmatism_James/Pragmatism_James.md`](./D_Oeuvres/Pragmatism_James/Pragmatism_James.md)
> (**119 l.**) : **13 citations collationnées mot à mot** sur le texte intégral de Project Gutenberg
> (PG 5116) **et** collationnées sur l'**exemplaire imprimé** Longmans, Green & Co. (1907, « New
> impression » 1908 numérisée par Internet Archive), dont la **pagination exacte** est donnée —
> les huit conférences, p. 3 à 301. Structure de l'œuvre relevée sur le **sommaire imprimé**
> (p. x-xii), sous-titres et cotes de pages compris.
> **Maillage** : 5 liens penseurs (James, Peirce, Dewey, Rorty, Renouvier — retours posés dans les
> cinq fiches), 2 concepts (`Vérité`, `Méthode` — retours posés), 4 disciplines, 1 période ;
> **7 liens entrants**. Postérité sourcée SEP (« William James », Goodman, rév. 2021-11-03 ; « Charles
> Sanders Peirce », rév. 2021-02-11).
> **Divergence signalée** : le sommaire imprimé porte « **A** Pragmatism's Conception of Truth »
> (lecture VI, p. xii) là où la transcription Gutenberg donne « Pragmatism's Conception of Truth ».
> **Décision de gabarit (prise)** : les **98** fiches sans `## Postérité` (90 dans `C_Philosophes/`,
> 8 dans `F_Auteurs_Contemporains/` — le chiffre de 86 annoncé dans les docs était périmé) sont
> **documentées comme assumées** dans [PLAN](./PLAN) §18.5.4 : ce n'est pas une dette de profondeur
> (`depth_metrics` → 0 sous seuil).
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 417 fichiers / 7 499 liens / 0 cassé ;
> profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **691 l.** ; couverture œuvre ↔ penseur
> **88/165 (53 %)** — 77 penseurs sans œuvre. Compteurs README corrigés (87→88 œuvres ;
> 416→417 fichiers ; 7 470→7 499 liens ; 690→691 l. d'INDEX ; 52→53 %).
> **Suite** : série S1, **5 œuvres restantes** — `Feuerbach` (*L'Essence du christianisme*, fr),
> `Giordano_Bruno`, `Jean_Bodin`, `Schelling`, `Parmenide`.
> Dernière mise à jour : **2026-11-12** — **Fiche Jack Kerouac créée (`a7c5d89`).**
> Kerouac (1922-1969) était **absent du coffre** : une seule mention de son nom, dans la fiche
> d'œuvre *Une saison en enfer* (Rimbaud). Création de
> [`C_Philosophes/Jack_Kerouac.md`](./C_Philosophes/Jack_Kerouac.md) (**112 l.**) : **8 hubs**
> (XXe siècle, tradition indienne, Littérature, Musique, Liberté, Authenticité, Méthode, Nature),
> **4 liens penseurs** (Proust, Rimbaud, Nietzsche, le Bouddha) et **7 citations statuées** —
> **4 collationnées** (*On the Road*, I,1 ; *Essentials of Spontaneous Prose*, 1957 ;
> *Belief and Technique for Modern Prose*, 1959 ; *Paris Review*, 1968) et **3 reproduites par des
> sources secondaires** (« The Origins of the Beat Generation », *Playboy*, juin 1959 ; *Firing
> Line*, 1968 ; *Some of the Dharma*). **Effet de bord traité** : le lien vers `Arthur_Rimbaud`
> faisait franchir à cette fiche le seuil de profondeur (7 → 8 citations, cible 50 → 80 l.) ; elle
> est complétée de **52 à 81 l.** (biographie reprise sur Britannica et la notice FR, sections
> « Idées clés — développement », « Réception », « Débats », « Notes personnelles »). **Mesures** :
> `quality_gate.py` → **PORTE OUVERTE** ; 416 fichiers / 7 470 liens / 0 cassé ; profondeur 0 ;
> citations 0/0 ; artefacts 0 ; `INDEX.md` **690 l.** ; couverture œuvre ↔ penseur
> **87/165 (52 %)**. Compteurs README corrigés. **Suite** : fiche d'œuvre *On the Road* (le rouleau
> de 1951 et l'édition de 1957).
> Dernière mise à jour : **2026-11-12** — **Fiche Slavoj Žižek créée (`3795ddf`).**
> Žižek (1949-) était **absent du coffre** : aucune fiche, quatre mentions en prose seulement
> (Lacan, dossier Lacan, Hardt et Negri, *Empire*). Création de
> [`F_Auteurs_Contemporains/Slavoj_Zizek.md`](./F_Auteurs_Contemporains/Slavoj_Zizek.md) (**139 l.**) —
> dossier `F_` et non `C_`, conformément au README (« penseurs récents ou vivants »). Biographie
> recoupée sur l'EGS, la Slovenska biografija et l'IEP. **7 citations** : **6 collationnées mot à mot**
> sur des textes intégraux en ligne (*The Matrix…*, 1999 ; *The Big Other…*, 1997, deux passages ;
> *The Interpassive Subject*, 1998 ; *The Act and Its Vicissitudes*, 2005 ; « What Rumsfeld… », 2004)
> et **1 reproduite par l'IEP** (la formule « they know it… »). Maillage : **8 hubs** (06, 07,
> Philosophie politique, Inconscient, Pouvoir, Simulacre, Vérité, Post-vérité) et **9 liens penseurs**
> (Hegel, Lacan, Marx, Freud, Sloterdijk, Jameson, Rorty, Habermas, Butler). **Correction d'outillage** :
> `verify_links.py` traitait `F_Auteurs_Contemporains` comme un hub et exigeait des retours
> penseur → penseur ; `THINKER_DIRS` inclut désormais `F_`, conformément à la règle d'asymétrie entre
> penseurs. **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 415 fichiers / 7 443 liens /
> 0 cassé ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` 688 l. ; couverture œuvre ↔
> penseur **87/164 (53 %)**. Compteurs README corrigés (147→148 penseurs ; 163→164 ; 414→415 fichiers ;
> 7 402→7 443 liens ; 685→688 l. d'INDEX). **Suite** : fiche d'œuvre *The Sublime Object of Ideology*.
> Dernière mise à jour : **2026-11-10** — **Concept `Généalogie` créé (`eca8c3c`).**
> Le concept était absent du coffre : **0 fiche** dans `E_Concepts/` (103 concepts), le mot ne vivait
> que comme section ou mention dispersée (Nietzsche, Foucault, `Methode`, `Nihilisme`…). Création de
> `E_Concepts/Genealogie/Genealogie.md` (**114 l.**) : le mot grec (γενεαλογία ; Platon, *Cratyle*
> 396c ; Hécatée ; Polybe) → Nietzsche (*Généalogie de la morale*, 1887 : provenance et fonction des
> valeurs, révolte des esclaves) → Foucault (1971 : *Ursprung* / *Herkunft* / *Entstehung*, « la
> généalogie est grise », histoire effective ; de l'archéologie à la généalogie, *Surveiller et punir*
> 1975) → méthode (trois déplacements) et limites (sophisme génétique, IEP). **6 citations
> collationnées mot à mot** : Nietzsche, *Généalogie de la morale*, Avant-propos § 6 et Première
> dissertation § 10 (trad. Henri Albert, 1900) ; Foucault, « Nietzsche, la généalogie, l'histoire »,
> § 1 et § 3 (*Dits et écrits*, t. II, n° 84). **5 fiches receveuses** : Nietzsche, Foucault,
> `Methode`, la *Généalogie de la morale* et *Surveiller et punir* ; retours bidirectionnels posés.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; 414 fichiers / 7 402 liens / 0 cassé ;
> profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` 685 l. ; couverture concept ↔ œuvre
> **104/104 (100 %)**. Compteurs README corrigés (103→104 concepts ; 413→414 fichiers ;
> 7 379→7 402 liens ; 684→685 l. d'INDEX).
> Dernière mise à jour : **2026-11-09** — **Concept `Nihilisme` créé (`b52ceec`).**
> Le concept était absent du coffre (0 fiche dans `E_Concepts/`, 0 lien, 16 fiches le mentionnaient
> seulement en prose). Création de `E_Concepts/Nihilisme/Nihilisme.md` (**115 l.**) : généalogie
> Jacobi (1799) → nihilisme russe de Tourgueniev (1862) → Nietzsche → Heidegger → Vattimo → Camus ;
> formes du nihilisme (moral, épistémologique, existentiel, politique) et distinctions avec le
> scepticisme, le pessimisme, le relativisme et l'absurde. **6 citations collationnées mot à mot** :
> Tourgueniev, *Pères et Enfants*, ch. V (trad. Charpentier, 1863) ; Nietzsche, *Le Gai Savoir*
> § 108, § 125, § 346, § 347 (trad. Henri Albert, 1901) ; Heidegger, GA 48, § 4, p. 39. Jacobi,
> Vattimo et Camus : paraphrases sourcées (SEP, IEP), non des citations littérales.
> **Maillage** : **11 fiches** — 9 penseurs (Nietzsche, Heidegger, Vattimo, Camus, Fichte,
> Soloviev, Tolstoï, Schopenhauer, Pyrrhon), `Neant` et la *Généalogie de la morale* ; retour
> bidirectionnel posé partout. **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ;
> 413 fichiers / 7 379 liens / 0 cassé ; profondeur 0 ; citations 0/0 ; artefacts 0 ;
> `INDEX.md` 684 l. ; couverture concept ↔ œuvre **103/103 (100 %)**. Compteurs README corrigés
> (102→103 concepts ; 411→413 fichiers ; 7 323→7 379 liens ; 679→684 l. d'INDEX).
> Dernière mise à jour : **2026-11-09** — **Nouvelle fiche : Nicolás Gómez Dávila (1913-1994).**
> `42883dd` — `C_Philosophes/Nicolas_Gomez_Davila.md` (113 l.) : biographie recoupée sur
> Wikipédia (en/es/fr), Picus, BibloRed et le Concejo de Bogotá ; 12 idées clés et **12 citations
> collationnées** sur l'édition 1977 des *Escolios* (archive.org) ; maillage par la période XXe et
> les concepts Souveraineté, Progrès, Liberté, Histoire. **Mesures** : 412 fichiers, 7 345 liens,
> 0 cassé, bidirectionnalité OK ; `quality_gate.py` → **PORTE OUVERTE** (7 garde-fous) ;
> `INDEX.md` régénéré (683 l.) ; couverture **87/163 (53 %)**. Compteurs README corrigés
> (146→147 penseurs ; 162→163 et 75→76 pour la couverture).
> Dernière mise à jour : **2026-11-06 (4ᵉ session)** — **Fiche Osho créée (penseur) ; couverture œuvre ↔ penseur 53 %.**
> Osho (Bhagwan Shree Rajneesh, 1931-1990) était **absent du coffre** : **0 mention** dans tout le
> dépôt. Création de `C_Philosophes/Osho.md` (**120 l.**) avec le maillage complet exigé par la
> règle 2 : **10 hubs** (2 périodes, la tradition indienne, 2 disciplines, 5 concepts) et
> **2 réciprocités de penseurs** (`William_James`, `Peter_Sloterdijk`). **Citations : 3 collationnées
> mot à mot** sur des extraits intégraux publiés par la bibliothèque officielle OSHO International
> Foundation (shop.osho.com — dont le **chap. 33** de *The Book of Secrets*, localisé par l'éditeur),
> et **6 reproduites par une source secondaire** avec référence précise (Fox 2002, Urban 1996,
> Goldman 2004, Osho 2004, Vedant 1982, Joshi 1982). **Défaut écarté** : la citation la plus
> frappante de la notice française est en « Référence nécessaire » — reprise interdite. Divergences
> signalées (751/750 malades à The Dalles, 600/650 titres, date d'origine de *Freedom* non recoupée).
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 411 fichiers / 7 323 liens /
> 0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
> `artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur **87/162 (53 %)**.
> **Suite** : `D_Oeuvres/Livre_des_secrets/` et `D_Oeuvres/Freedom/`. Détail : [PLAN](./PLAN) §22.
> Dernière mise à jour : **2026-11-06 (3ᵉ session)** — **Lot Spencer soldé + porte de qualité automatisée.**
> Le seul travail resté non commité — le brouillon du lot Spencer du 05-11
> (`D_Oeuvres/First_Principles_Spencer/`) — a été repris, collationné mot à mot sur le texte
> primaire (Gutenberg PG 55046, 1 077 038 o) et commité (`b064418`) : **89 l.**, **6 citations
> collationnées** (5 dans le texte, chacune **une seule fois** ; 1 rapportée via la SEP) ;
> la section « Structure de l'œuvre », restée en points de suspension, est reconstruite d'après
> la table des matières de l'édition 1863 (Partie I : 5 chapitres ; Partie II : 17 chapitres).
> **3 défauts corrigés** : (1) **localisations fausses** — 2 citations sur 3 étaient attribuées à
> « Part. II, ch. II » alors qu'elles sont en **ch. I, § 41** et **ch. I, § 40** ; (2) **majuscule
> abaissée** — « the phenomena » là où le texte porte « The phenomena » ; (3) section « Structure »
> jamais rédigée. **Postérité corrigée** : la paternité de « survival of the fittest » est celle
> de **Spencer**, non de Darwin (SEP) ; les 2 mentions de « Spencer » dans l'*Origine des espèces*
> de 1859 désignent **Lord Spencer** (élevage bovin) — vérifié sur le texte de la 1re édition
> (PG 1228). Réciprocité : `C_Philosophes/Karl_Marx.md` pointe désormais vers l'œuvre.
> **Porte de qualité** : `scripts/quality_gate.py` — un seul point d'entrée qui enchaîne les
> 7 garde-fous et sort en code ≠ 0 dès qu'un seul échoue (testé en négatif) ;
> **le premier run de la CI a trouvé 3 liens à la mauvaise casse** (`Zenon_de_kition` au lieu de
> `Zenon_de_Kition`, dans `Seneque`, `Epictete`, `Marc_Aurele`) que macOS ne pouvait pas voir
> (système de fichiers insensible à la casse) — corrigés, et une 7ᵉ porte « casse des liens »
> a été ajoutée pour rendre l'écart visible aussi en local ;
> `.github/workflows/quality.yml` la rejoue à **chaque push sur `main` et à chaque PR**.
> Le README porte le badge et ses compteurs périmés ont été remis à jour (144→145 penseurs,
> 75→87 œuvres, 101→102 concepts, 391→410 fichiers, 6 096→7 293 liens).
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 410 fichiers /
> 7 293 liens / 0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check`
> 0/0 ; `artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur
> **87/161 (54 %)**. Détail : [PLAN](./PLAN) §21.
> Dernière mise à jour : **2026-11-06 (2ᵉ session)** — **Fiche John Dewey créée (penseur + œuvre) ; couverture œuvre ↔ penseur 51 % → 54 %.**
> John Dewey (1859-1952) était **absent du coffre** : 12 mentions de son nom y traînaient, dont 2
> désignant l'**homonyme** Melvil Dewey (classification décimale, 1876) — exclues et signalées.
> Création de `C_Philosophes/John_Dewey.md` (**114 l.**, **6 citations collationnées** : PG 852,
> 25172, 37423, 71000 ; biographie sur la « Short Chronology » de la SEP — Hildebrand, rév.
> 2024-03-31) et de `D_Oeuvres/Democracy_and_Education/` (**97 l.**, **7 citations collationnées**
> sur le texte intégral de Gutenberg PG 852) — **13 citations**, chacune présente une seule fois
> dans sa source. Maillage : **11 mentions transformées en wikilinks** (`Peirce`, `William_James`,
> `Rorty`, `Habermas`, `Russell`, `Verite`, `Ecologie_Politique`) + **retours de hubs** (`Verite`,
> `Progres`, `Methode`, `Epistemologie`, `Ethique` — nouvelle section « Le XXe siècle : la
> démocratie comme mode de vie » —, `Philosophie_Politique`, `05_XIXe_Siecle`, `06_Xxe_Siecle`) +
> **4 réciprocités d'œuvre** dans `Peirce`, `James`, `Rorty`, `Marx` (la règle « hub → penseur ⇒
> retour exigé » l'impose). **Un défaut corrigé sur la fiche neuve** : la formule « l'avance de
> l'éthique et de l'esthétique », attribuée à *The Public and Its Problems* (1927), est **absente
> de l'ouvrage** (0 occurrence de « aesthetic ») — remplacée par une citation collationnée du même
> livre. Couverture œuvre ↔ penseur : **83/160 (51 %) → 87/161 (54 %)**. **Mesures** :
> `verify_links` 409 fichiers / 7 270 liens / 0 cassé / 0 fuite ; `--bidirectional` OK ;
> `depth_metrics` 0 ; `citation_check` 0/0 ; `artifact_check` 0 ; `build_index --check` à jour.
> Détail : [PLAN](./PLAN) §20.
> Dernière mise à jour : **2026-11-06** — **Revue de véracité du lot du 05-11 : 5 défauts corrigés, 12/12 citations collationnées.**
> Les deux fiches d'œuvres créées le 05-11 (`b5f7fff` Saint-Simon, `2c30155` Taine) ont été
> recollationnées sur les textes primaires (Wikisource FR) : **6/6 citations pour chacune**,
> 12/12 au total — les désaccords apparents venaient des espaces insécables et des apostrophes
> courbes de la transcription, puis du marqueur de note `[25]`, non du texte. Corrections :
> (1) `D_Oeuvres/Les_Origines_de_la_France_contemporaine/` — **texte corrompu** « cartes
> deonado le Comité ecclésiastique » → « les cent cartons du Comité ecclésiastique » (Préface,
> 1875) ; (2) structure des parties : La Révolution = **vol. 3-8** et non 5-8 (*L'Anarchie*
> t. 3-4, *La Conquête jacobine* t. 5-6, *Le Gouvernement révolutionnaire* t. 7-8 — dates relevées
> sur les pages de titre de l'édition Hachette) ; (3) pagination de la thèse de centralisation
> précisée (ch. IV, § V « Le roi », **p. 121**) ; (4) `C_Philosophes/Taine.md` — « Six volumes »
> → **onze volumes** (catalogue Hachette : « index général des onze volumes », 1914) ;
> (5) `D_Oeuvres/Nouveau_Christianisme/` — **édition de référence inversée** : le texte collationné
> est celui des *Œuvres complètes* (Dentu, 1869, p. 99-192), et non l'édition de 1825 ; citation
> 6 corrigée (« il **a été** supérieur aux laïques »). Deux compléments de sourçage :
> `C_Philosophes/Saint_Simon.md` — formulation **attestée** de la formule « âge d'or » (épigraphe
> du *Producteur* ; rapporté, le journal n'ayant pas été ouvert) ; `C_Philosophes/Nietzsche.md` —
> la critique de Taine est désormais sourcée (*Généalogie de la morale* II §12 ; *Humanities*
> 5/3, 2016). **Mesures** : `verify_links` 407 fichiers / 7 216 liens / 0 cassé / 0 fuite ;
> `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ; `artifact_check` 0 ;
> `build_index --check` à jour. Détail : [PLAN](./PLAN) §19.
> Dernière mise à jour : **2026-11-05** — **Série S1 : 5/12 fiches d'œuvres créées, couverture 48 % → 51 %.**
> `88a78fe` **Berkeley, *Principes de la connaissance humaine*** (1710, 74 l.) — 5 citations
> collationnées sur le texte anglais (Project Gutenberg PG 4723) : §3, §6, §23, §27, §51 ;
> maillage par `George_Berkeley` (« Œuvre centrale »), `Idealisme_subjectif` et `Empirisme`,
> avec retours dans Locke, Hume et Kant. `7379542` **Galilée, *Discorsi*** (1638, 72 l.) —
> 4 citations collationnées sur la traduction Crew–De Salvio (Wikisource) ; maillage par
> `Galilee`, avec retours dans Newton et Aristote. Le lien vers Newton a fait passer cette
> fiche de 7 à 8 citations, donc sous la cible de 80 lignes : `Isaac_Newton` est complétée
> (section « Postérité », 80 l.) et un bullet égaré après son pied de fiche est remis dans
> les Hubs. **Lot du 02-11** : **Diogène de Sinope — *Les Apophthegmes de Diogène*** (80 l.) —
> corpus d'anecdotes et maximes transmis par Diogène Laërce (VI, 22–81) ; 5 citations
> rapportées (Plutarque, Diogène Laërce) ; maillage par `Diogene_de_Sinope`, `Cynisme`,
> `Liberte`, `Eudaimonia`, `Ataraxie`, `Examen_de_vie`, `Intellectualisme_moral` ; retours
> bidirectionnels posés. **Lot du 05-11** : `b5f7fff` **Saint-Simon, *Nouveau Christianisme***
> (1825, 93 l.) — **6 citations collationnées** mot à mot sur le texte de 1825 (Wikisource FR) ;
> le texte publié n'est qu'un **fragment** (avant-propos + premier dialogue ; parties par
> religion annoncées et jamais écrites) ; **correction** : la formule « L'âge d'or du genre
> humain n'est point derrière nous » est **absente** du texte collationné (recherche : 0
> occurrence) — le statut « attribué » est durci dans la fiche de l'auteur ; maillage par
> `Saint_Simon` (« Œuvre centrale »), `05_XIXe_Siecle/periode`, avec retours dans Comte, Marx,
> Engels, Fourier, Owen, Proudhon. `2c30155` **Taine, *Les Origines de la France contemporaine***
> (1875-1894, 93 l.) — **6 citations collationnées** mot à mot sur le t. 1 (Wikisource FR,
> éd. Hachette 1909) ; structure et éditions relevées (11 volumes, 3ᵉ partie inachevée, mort
> de Taine en 1893, dernier volume en 1894) ; la citation de la centralisation administrative
> est recontrôlée (livre I, ch. IV, p. 93 sqq.) et la formule des « crocodiles » reste
> **rapportée** (texte non ouvert) ; le concept `Determinisme` a été complété (36 → 53 l.)
> parce que le nouveau lien le faisait passer sous la cible de profondeur, avec retours dans
> `Taine` et `Karl_Marx`. **Mesures** : 83/160 penseurs avec œuvre (51 %), 77 sans œuvre ;
> `depth_metrics` 0 sous seuil ; `verify_links` 0 cassé (407 fichiers, 7 216 liens) ;
> `--bidirectional` OK ; `citation_check` 0/0 ; `artifact_check` 0.
> Reste 7 œuvres pour boucler S1 : [PLAN](./PLAN) §18.5.2.
> Dernière mise à jour : **2026-10-31** — **Spot-check des pieds `2026-09-23` : 18 citations collationnées sur 5 fiches, 1 correction.**
> Deux commits : `b0bd5c5` (Galilee — *Discorsi*, Crew–De Salvio, p. 198, mot à mot) et `b9c9bd8`
> (les quatre autres). Résultat par fiche : **Machiavel 12/12** collationnées dans la traduction
> Périès (éd. Louandre, 1855) sur Wikisource — aucune correction ; **Taine 2/7** (*Origines*,
> préface et *L'Ancien Régime* I.4 ; « centralisation **administrative** » rétablie, la citation
> était tronquée) ; **Fichte 3/5** (Smith 1848, *Vocation of Man* III ; Kroeger 1889,
> *Science of Rights* I.1 et Introduction II) ; **Feuerbach 0/6** (textes allemands absents de
> de.wikisource, *Thesen* inatteignables) ; Galilee 1/4. Les citations non atteintes gardent leur
> statut « adossée à une source secondaire », désormais écrit au pied de fiche — rien n'est
> présenté comme collationné qui ne l'est pas. Détail : [PLAN](./PLAN) §18.5.1.
> Dernière mise à jour : **2026-10-29** — **Dette de fusion soldée : les 37 fiches de `5ce4129` auditées, 24 corrigées ; 11 pieds dédupliqués ; docs réalignés sur le disque.**
> Huit commits : `943bb61` Galilee · `21a2009` Machiavel · `2af8e51` Feuerbach · `0fbcfe5` Plotin ·
> `db4d37a` pieds (7 fiches) · `ab220e8` tranche A (16 fiches) · `c091d5c` tranche B (7) ·
> `2996136` tranche C (11). La fusion `5ce4129` avait réinjecté **88 sections** de septembre dans
> **37 fiches**, dont 4 `## Notes personnelles` non sourcées qui **défaisaient** le fact-check du
> 2026-09-23 : « Ficin (l'âme du monde) » et « inventeur de la science moderne » chez Galilee,
> « anti-italiens » chez Machiavel, contrefactuel Marx et « retour à Feuerbach » chez Feuerbach,
> « le philosophe antique le plus influent » chez Plotin. **Décision** : notes **réécrites** (pas
> supprimées) — notes de lecture, sans assertion factuelle non sourcée.
> **Audit des 37 fiches** : **24 corrigées, 13 conformes** (Renouvier, Rawls, Hill Green, Renan,
> Berkeley, Merleau-Ponty, Saint-Simon, Aristote, Diderot, Fichte, Platon, Augustin, Mill).
> Corrections notables : Diogène (3 citations non attestées), Locke (citation de l'*Essai* au
> mauvais livre), Russell (formule de Wittgenstein), Kierkegaard (« fondateur »), Hobbes
> (« sale »), Pyrrhon (Arcésilas, Pascal), Foucault et Habermas (superlatifs), Rousseau
> (« le seul »), Spinoza (formules de Hegel), Érasme (« crible de Satan »), Bruno (dates du
> procès romain). Détail : [PLAN](./PLAN) §18.4.
> **Mesures du jour** : `verify_links.py` **402 fichiers · 7 111 liens · 0 cassé · 0 fuite** ;
> `--bidirectional` **0 manquante** (le « 39 retours » des docs était périmé : soldé par `6932b84`) ;
> `depth_metrics.py` **0 sous seuil** ; `citation_check.py` **0 erreur, 0 avertissement** ;
> `artifact_check.py` **0** ; `INDEX.md` régénéré ; `coverage_report.py` : 73/160 œuvres (45 %),
> 101/102 concepts.
> Dernière mise à jour : **2026-10-20** — **Session R1→R7 : l'ossature du coffre est complète.**
> Sept lots, un commit chacun : **R1** l'instrument (`coverage_report.py`, `citation_check.py`,
> `artifact_check.py` — les mesures deviennent reproductibles, et les défauts qu'elles révèlent
> sont corrigés dans le même lot) ; **R2** et **R3** la couche œuvres (25 fiches créées pour les
> 25 penseurs les plus cités, une œuvre centrale chacun) ; **R4** les 28 concepts sans œuvre
> (13 œuvres créées, couverture 85 % → 100 %) ; **R5** les concepts manquants (`Teotl`) et
> l'ancrage des figures de tradition faibles ; **R6** `INDEX.md`, la table des matières, générée
> par `scripts/build_index.py` ; **R7** l'audit de citation (74 avertissements → 0) et la
> checklist A7 publiée.
> **Résultat** : 75 fiches d'œuvres, 101 concepts, 143 fiches de penseur, 6 009 liens, 0 cassé,
> 0 sous le seuil de profondeur, 0 erreur de citation, 0 artefact, couverture concept↔œuvre
> 100 %, forces faibles 0, orphelins 0, penseurs invisibles 0. **Détail** : [PLAN](./PLAN) §17.
> **Reste ouvert** : 91 fiches de penseur sur 159 n'ont aucune œuvre liée — c'est désormais un
> choix d'arbitrage (une œuvre par thinker cité, dans l'ordre des citations) et non une dette
> bloquante ; la suite possible est une série S1→S5 sur les penseurs de rang 25 à 60.
>
> Dernière mise à jour : **2026-10-20** — **Session Q1→Q4 : la structure du coffre est réparée.**
> Quatre lots, un commit chacun : **Q1** création de 7 fiches d 'œuvres manquantes (Métaphysique
> d 'Aristote, Apologie de Socrate, Criton, Encyclopédie, Essais, Cinquième Méditation, De l 'âme)
> + maillage ; **Q2** ancrage des 11 œuvres canoniques à ≤ 2 liens ; **Q3** index des pages de
> période (19 → 2 penseurs invisibles) et 2 micro-dettes ; **Q4** traditions (Philon, Maïmonide,
> Ibn Khaldoun créés ; Dōgen et Watsuji rattachés à la tradition japonaise).
> **Résultat** : 37 fiches d 'œuvres, 71/99 concepts reliés à une œuvre (20 % → 72 %), 0 œuvre
> à ≤ 2 liens, 152 fiches de penseur, 4 933 liens, 0 cassé. **Détail** : [PLAN](./PLAN) §16.
> **Reste ouvert** : 116 fiches de penseur sur 152 n 'ont aucune œuvre liée (limite structurelle :
> 37 œuvres pour 152 penseurs) ; 5 figures de tradition à ≤ 2 liens.
>
> Dernière mise à jour : **2026-10-20** — **Session P9→P21 : la file des concepts sous seuil est vidée. 37 → 0.**
> Treize lots (P9→P21), 37 concepts remis au niveau de profondeur, du plus cité au moins cité :
> `Theorie_des_Formes` 81 l. · `Ignorance_socratique` 60 · `Moteur_immobile` 60 · `Scolastique` 61 ·
> `Intentionnalite` 65 · `Nominalisme` 64 · `Idee_innee` 70 · `Obedissance_a_la_conscience` 59 ·
> `Les_quatre_causes` 73 · `Anthropocene` 49 · `Differend` 37 · `Simulacre` 52 · `Heteronormativite` 38 ·
> `Performativite` 41 · `Modernite_liquide` 37 · `Juste_milieu` 63 · `Causalite` 68 · `Symbole` 64 ·
> `Communs` 48 · `Idee` 34 · `Matiere` 38 · `Determinisme` 35 · `Ethique` 36 · `Memoire` 36 ·
> `Espace` 37 · `Refoulement` 36 · `Savoir` 44 · `Mystere` 33 · `Musique` 36 · `Correspondance` 30 ·
> `Zoon_politikon` 47 · `Question_socratique` 45 · `Socratisme` 46 · `Inconscient` 55 · `Forme` 47 ·
> `Libre_arbitre` 47 · `Responsabilite` 47.
> **Détail** : [PLAN](./PLAN) §15. **Reste ouvert** : plus aucun item sous le seuil de profondeur ;
> les pistes suivantes sont qualitatives (A5 liens concept→enseignement, A6 publication, A7 checklist).
> Verify : **339 fichiers, 4675 liens, 0 cassé, 0 fuite** ; bidirectionnalité à z dette hors `Shankara→Plotin`
> (voulue). `depth_metrics.py` : **TOTAL sous seuil : 0** (0 penseur, 0 œuvre, 0 concept).
>
> Dernière mise à jour : **2026-10-20** — **Session P1→P8 : 18 concepts remis au niveau de profondeur, 55 → 37 concepts sous seuil.**
> **Un lot = un commit**, trois fiches par lot, du plus cité au moins cité ; aucune fiche ni œuvre créée, seulement
> de la profondeur là où le graphe cite déjà. **18 concepts sortis du seuil** : `Angoissee` (26 → 75 l.) ·
> `Conscience` (39 → 66) · `Temps` (35 → 57) · `Mort` (20 → 55) · `Examen_de_vie` (20 → 56) ·
> `Beaute_Esthetique` (28 → 54) · `Dignite_Homme` (25 → 53) · `Scepticisme` (25 → 67) · `Observation` (26 → 51) ·
> `Realisme_des_universaux` (26 → 56) · `Augustinisme` (26 → 55) · `Argument_ontologique` (25 → 56) ·
> `Post-verite` (23 → 48) · `Maieutique` (21 → 56) · `Utopie` (25 → 55) · `Metarecit` (25 → 47) ·
> `Tolerance` (25 → 59) · `Intellectualisme_moral` (20 → 47) · `Fides_quaerens_intellectum` (26 → 63).
> **Œuvre complétée** : `Critique_Jugement_Kant` (58 → 71 l.) — elle repassait sous le seuil de 70 l., une œuvre
> citée ≥ 3 fois relevant de 70 et non de 55 ; trois Anglicismes de l'ancienne version corrigés.
> **Citations** : reprise exclusive du corpus (donc déjà vérifiées) ou **paraphrase signalée** ; aucun texte
> français disponible n'a été présenté comme citation.
> **Réciproques** : posées dans le même commit (31 fiches penseurs) — Anselme, Thomas d'Aquin, Augustin, Platon,
> Aristote, Diogène, Épicure, Épictète, Kant, Descartes, Mill, Rawls, Habermas, Foucault, Lyotard, Nietzsche,
> Baudrillard, Socrate, Xénophon, Montaigne, Locke, Voltaire, Montesquieu, etc.
> Verify : **339 fichiers, 4530 liens, 0 cassé, 0 fuite** ; bidirectionnalité à z dette hors `Shankara→Plotin`
> (voulue). `depth_metrics.py` : **0 penseur, 0 œuvre sous seuil** ; **37 concepts** (contre 55).
> Détail : [PLAN](./PLAN) §13.
>
> Dernière mise à jour : **2026-10-19** — **Session N1→N3 « Angoisse existentielle » : 1 concept séparé, 3 penseurs et 4 œuvres stoïciennes créés.**
> **Concept** : `E_Concepts/Angoisse_existentielle/Angoisse_existentielle.md` (102 l.) — **séparé** de `Angoissee`,
> qui reste la catégorie technique (vertige kierkegaardien, néant heideggérien, conscience de sa propre possibilité).
> Grille de huit troubles existentiels, un par philosophe : Épicure (peur de la mort) · Épictète (ce qui ne dépend pas
> de nous) · Sénèque (le temps qui se perd) · Marc Aurèle (agitation, insatisfaction) · Schopenhauer (le regard des
> autres) · Kierkegaard (temps perdu, désespoir) · Sartre (solitude, oisivité, ennui) · Camus (absence de sens).
> **Penseurs** : `Epictete` (85 l.) · `Seneque` (93 l.) · `Marc_Aurele` (87 l.) — les trois stoïciens qui manquaient.
> **Œuvres** : `Manuel_d_Epictete` · `Entretains_Epictete` · `Lettres_a_Lucilius_Seneque` (70 l. chacune) ·
> `Pensees_Marc_Aurele` (73 l.).
> **Citations vérifiées** : Épictète (Manuel ch. 1, 3, 5 — éd. Schenkl 1916 ; Entretiens I.1 — trad. Courdaveaux
> 1862), Sénèque (Lettres à Lucilius I — trad. Baillard 1914 ; Lettre 103 et De la colère II.10 en note de la trad.
> Barthélemy-Saint-Hilaire), Marc Aurèle (Pensées II.1, 2.4, 2.6, 2.13, 2.14, 2.16, 2.17 — trad.
> Barthélemy-Saint-Hilaire 1876) ; paraphrases **signalées** là où le texte français n'est pas disponible.
> **Retours** : 8 fiches philosophes + `01_Antiquite/periode.md` + `01_Antiquite/Ecoles_hellenistiques/periode.md`
> + Zénon de Kition, Épicure, Pascal, Montaigne, Pétrarque.
> Verify : **339 fichiers, 4330 liens, 0 cassé, 0 fuite** ; bidirectionnalité à z dette hors `Shankara→Plotin` (voulue).
> `depth_metrics.py` : **0 penseur, 0 œuvre sous seuil** ; 55 concepts (inchangé). Détail : [PLAN](./PLAN) §12.
>
> Dernière mise à jour : **2026-10-18** — **Relance M1→M4 : 19 œuvres/penseurs/concepts supplémentaires, 89 → 55 items sous seuil.**
> **0 œuvre et 0 penseur sous seuil** ; 5 œuvres et 9 penseurs corrigés (dates, œuvres, attributions : Moréas, Poe, Lefebvre, Stiegler, Newton…).
> **Concepts** : 14 petits gaps soldés + 6 concepts très cités à 45 l. (Aliénation, Langage, Substance, Téléologie, Souveraineté, Authenticité).
> Verify : **331 fichiers, 4162 liens, 0 cassé, 0 fuite** ; bidirectionnalité à z dette hors `Shankara→Plotin` (voulue).
>
> Mise à jour précédente : **2026-10-18** — **Session d'approfondissement L1→L8 : 28 fiches réparées/enrichies, 113 → 89 items sous seuil.**
> **Hubs réparés** : Mill 45→87 l. (attributions fausses), Arendt 49→86 l. (œuvre « Pensée sans rideau » inexistante).
> **Œuvres** : Méditations 70, Hume 76 (confusion Locke/Hume), Organon 67, Généalogie 65, Bauman 65, Baudrillard 70, Différend 71.
> **Concepts** : 12 noyaux ≥ 45 l. (Liberté, Vérité, Connaissance, Être, Justice, Raison, Dialectique, Bien, Méthode, Progrès, Histoire, Eudaimonia).
> **Penseurs** : Baudelaire 81, Buber 80 ; doublon Kierkegaard fusionné dans Soren_Kierkegaard (90 l.).
> **A1 réécrit** : République 85, Critique raison pure 85, Éthique Spinoza 82, Être et Temps 82 (coquilles et non-sens corrigés).
> Verify : **331 fichiers, 4112 liens, 0 cassé, 0 fuite** ; bidirectionnalité à z dette hors `Shankara→Plotin` (voulue).
>
> Mise à jour précédente : **2026-10-16** — **FINISONS TOUT : backlog entièrement soldé.**
> **3 fiches spiritualistes créées** : Victor Cousin (éclectisme, philosophie officielle), Théodore Jouffroy
> (« Comment les dogmes finissent », 1825), Jules Lequier (« faire la vérité », ami de Renouvier) — ≥ 90 l. chacune,
> retours du courant + liens thinker→thinker (Ravaisson, Taine, Renouvier, Boutroux). **Traditions soldées** :
> `periode.md` pour Chinoise et Indienne + retours dans les 6 fiches penseurs (+ Dogen, Leibniz).
> **Bidirectionnalité complète** : les 58 retours concept→penseur manquants posés (dette des lots E_Concepts enrichi).
> **Conventions rétablies** : « 0 accent dans noms » — Mystère→Mystere, Littérature→Litterature,
> Stéphane_Mallarmé/Guillaume_Budé/Pierre_de_la_Ramée renommés ASCII ; doublon Rêve/Reve fusionné dans `Reve`.
> **Seconde passe œuvres courtes** : Summa Theologiae 72 l. (**citation fausse Socrate retirée**, guide de lecture),
> Le Différend 64 l., Condition postmoderne 53 l. (coquilles « l'singularité », « apresentarions », *Sprachspiele*).
> **Pouvoir ↔ Hardt & Negri/Empire** ; **Nature ↔ Aristote/Spinoza**. **P3 clôturé** : Zénon de Kition vérifié
> contre Diogène Laërce VII — chargement de **pourpre** (non « peinture »), vente de cargaison attestée.
> **Plus aucune dette, plus aucun item de vérification en suspens** ([VERIFICATION_TODO](./VERIFICATION_TODO)).
> Verify : **332 fichiers, 4023 liens, 0 cassé, 0 fuite** ; bidirectionnel vert sur les 5 zones (hors `Shankara→Plotin`, voulue).
>
> Mise à jour précédente : **2026-10-14** — **Lot 4 TERMINÉ** : Beauté/Esthétique ✅, Néant ✅, Substance_ousia enrichie. **Section Symbolisme CRÉÉE** : 5 fiches penseurs (Baudelaire, Mallarmé, Verlaine, Rimbaud, Moréas) + 4 concepts (Symbole, Rêve, Mystère, Musique) + discipline Littérature. **7 œuvres enrichies** : Simulacres Baudrillard, Être et temps Heidegger, Condition postmoderne Lyotard, Critique Jugement Kant, Le Différend Lyotard, Empire Hardt & Negri, Ethique Nicomee Aristote. **Système de vérification mis en place** : VERIFICATION_TODO.md avec grille 3 niveaux.
> - **K5 TERMINÉ** : 8 traditions non-occidentales complètes (Africaine, Chinoise, Indienne, Moyen_Orientale, Hebraique, Islamique, Japonaise, Prescolombienne) + 4 fiches penseurs (Buber, Dogen, Levinas, Watsuji).
> - **K6 TERMINÉ** : 26 œuvres dans D_Oeuvres/ dont Second_Sexe_Beauvoir, Etre_et_Neant_Sartre, Capital_Marx enrichies.
>
> ### ✅ BLOQUANT CLOS — B0 et B1 faits
> - **B0** (`6242b6a`, `c314fdb`, `295c1ee`, `b0f11f4`) : 7 fichiers du 30/09 commités, `.worktrees/` et `.pi/` gitignorés.
> - **B1.a** (`31791cb`) : 20 retours penseur→courant (07) ; Lyotard et Bauman portent `## Hubs` et ≥ 85 lignes.
> - **B1.b** (`f3fa1db`) : 6 retours discipline→penseur — Socrate→Épistémologie, Rousseau/Bostrom/Morton→Éthique,
>   Schopenhauer→Existentialisme, Sartre→Phénoménologie (apparu après le plan).
> - `verify_links.py` : **0 lien cassé** · 2282 liens · 0 fuite `wiki/` · `--bidirectional 07` OK · `--bidirectional B_Disciplines` OK.
> - Restent **12 manquances préexistantes** (`PLAN.md` §2.c), hors dette neuve.
>
> - ~~**[P4] 12 manquances préexistantes**~~ ✅ FAIT (`8a75c73`) — Kant ×7, Schopenhauer ×2, Beauvoir, Thomas d'Aquin ; notes `06_Xxe_Siecle/{plan,Axe2_Intro}.md` archivées dans `notes/`. Graphe **à z dette** (hors `Shankara→Plotin`, asymétrie voulue).
>
> **Arbitrage §4 tranché (2026-10-05)** : **corpus d'abord.** `strategie/roadmap-monetisation.html` fusionné dans `main` (`737aaf5`) mais **non adopté** ; worktree et branche `feat/auto-20260930` supprimés.
>
> **§3 clos** (`69ccadd`) : style de liens **unifié sur la racine**. **P4 clos** (`8a75c73`) : graphe à z dette (hors `Shankara→Plotin`, voulu).
>
> **K1 COMPLET (2026-10-05)** — « Philo de la technique / IA » de bout en bout :
> - **lot 1** : [[C_Philosophes/Simondon|Simondon]] 96 l., [[C_Philosophes/Thales|Thalès]] 93 l., [[C_Philosophes/Heraclite|Héraclite]] 85 l., [[C_Philosophes/Parmenide|Parménide]] 85 l., [[C_Philosophes/Empedocle|Empédocle]] 85 l. (`f7df920` → `20852d6`).
> - **lot 2** : [[C_Philosophes/Bergson|Bergson]] 98 l. (`227fba3`, + §IX de `05_XIXe_Siecle/periode` et 4 disciplines) · [[C_Philosophes/Norbert_Wiener|Wiener]] 93 l. (`b82a808`, + §V de `06_Xxe_Siecle/periode`, IA/transhumanisme, 3 disciplines).
> - **lot 3 — les 7 concepts** : [[E_Concepts/Milieu_associe/Milieu_associe|Milieu associé]] (`eb2d081`), [[E_Concepts/Surveillance/Surveillance|Surveillance]] (`d08f2e5`), [[E_Concepts/Psychopouvoir/Psychopouvoir|Psychopouvoir]] (`59913ce`), [[E_Concepts/Pharmakon/Pharmakon|Pharmakon]] (`7fb1f38`), [[E_Concepts/Alignement/Alignement|Alignement]] (`dc27c8f`), et la paire milésienne [[E_Concepts/Arche/Arche|Archè]] + [[E_Concepts/Apeiron/Apeiron|Apeiron]] (`7e0283d`).
> - Chaque unité a posé ses **retours bidirectionnels dans le même commit**. `verify_links.py` : 228 fichiers, 2577 liens, 0 lien cassé, 0 fuite ; bidirectionnel : 1 seule manquance (l'asymétrie voulue Shankara→Plotin).
> - **K1 COMPLET (2026-10-05)** — « Philo de la technique / IA » de bout en bout :
> - **lot 1** : [[C_Philosophes/Simondon|Simondon]] 96 l., [[C_Philosophes/Thales|Thalès]] 93 l., [[C_Philosophes/Heraclite|Héraclite]] 85 l., [[C_Philosophes/Parmenide|Parménide]] 85 l., [[C_Philosophes/Empedocle|Empédocle]] 85 l. (`f7df920` → `20852d6`).
> - **lot 2** : [[C_Philosophes/Bergson|Bergson]] 98 l. (`227fba3`, + §IX de `05_XIXe_Siecle/periode` et 4 disciplines) · [[C_Philosophes/Norbert_Wiener|Wiener]] 93 l. (`b82a808`, + §V de `06_Xxe_Siecle/periode`, IA/transhumanisme, 3 disciplines).
> - **lot 3 — les 7 concepts** : [[E_Concepts/Milieu_associe/Milieu_associe|Milieu associé]] (`eb2d081`), [[E_Concepts/Surveillance/Surveillance|Surveillance]] (`d08f2e5`), [[E_Concepts/Psychopouvoir/Psychopouvoir|Psychopouvoir]] (`59913ce`), [[E_Concepts/Pharmakon/Pharmakon|Pharmakon]] (`7fb1f38`), [[E_Concepts/Alignement/Alignement|Alignement]] (`dc27c8f`), et la paire milésienne [[E_Concepts/Arche/Arche|Archè]] + [[E_Concepts/Apeiron/Apeiron|Apeiron]] (`7e0283d`).
> - Chaque unité a posé ses **retours bidirectionnels dans le même commit**. `verify_links.py` : 228 fichiers, 2577 liens, 0 lien cassé, 0 fuite ; bidirectionnel : 1 seule manquance (l'asymétrie voulue Shankara→Plotin).
> - **Huelseley** now confirmed as **Julian + Aldous Huxley** (2026-10-12, `a0679eb`) — K1 fully complete. **Haraway** renvoyée en K3. **Dettes Bergson/Wiener comblées** (2026-10-08).
## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [README](./README) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-11-05, remesuré sur disque)

> Compteurs **remesurés** le 05-11 (`ls`, `coverage_report.py`). La version précédente datait
> du 10-09 : elle était périmée sur six lignes.

| Zone | Statut réel |
| --- | --- |
| `C_Philosophes/` (par penseur) | ✅ **137 fiches** remplies, qualité homogène — de Thalès à Latour (+ Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla, Kuhn, Morton, Bostrom, Hardt & Negri, Butler, Xenophon, Abelard, Antisthene) ; **160 penseurs** au total avec les traditions et les auteurs contemporains — couverture œuvre ↔ penseur **83/160 (51 %)** |
| `01_Antiquite` | ✅ `periode.md` top-level (synthèse 4 sous-périodes) + **3 sous-dossiers** (`Socrate_Platon_Aristote/`, `Ecoles_hellenistiques/`, `Neoplatonisme/`) — `Pre_socratiques/` n'existe plus : les 4 pré-socratiques ont été rapatriés dans `C_Philosophes/` (`1430e50`) |
| `02_Moyen_Age` | ✅ `periode.md` + 2 courant fiches (`Patristique/`, `Scolastique/`) |
| `03_Renaissance` | ✅ `periode.md` + 3 courant fiches (`Humanisme/`, `Philosophie_Politique/`, `Science/`) |
| `04_Modernite` | ✅ `periode.md` + 3 courant fiches (`Rationalisme/`, `Empirisme/`, `Lumieres/`) |
| `05_XIXe_Siecle` | ✅ `periode.md` + **5 courant fiches** (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`, `Spiritualisme/`) |
| `06_Xxe_Siecle` | ✅ `periode.md` + **9 sous-dossiers** : courants (`Existentialisme/`, `Phenomenologie/`, `Philosophie_Analytique/`, `Philosophie_du_Langage/`, `Cybernetique/`, `Symbolisme/`) + penseurs (`Deleuze/`, `Derrida/`, `Lacan/`) ; `plan.md` et `Axe2_Intro.md` archivés dans `notes/` |
| `07_Contemporain` | ✅ `periode.md` + **4 courant fiches** (`IA_Transhumanisme/`, `Postmodernisme/`, `Ecologie_Politique/`, `Genre_et_Critique/`) + 6 penseurs (Lyotard, Bauman, Hardt & Negri, Butler, Latour, Morton, Bostrom) dans `C_Philosophes/` |
| `A_Grege_Traditions/` | ✅ **8 traditions, 24 fiches** (16 fiches de penseur) : Chinoise (4), Indienne (4), Moyen_Orientale (4), Hébraïque (3), japonaise (3), Africaine (2), Islamique (2), Précolombienne (2) |
| `B_Disciplines/` (11 dossiers) | ✅ **11/11 remplies** : 2 historiques + 9 fiches-matières ; **section Bioéthique ajoutée à `Ethique/`** (Stiegler, Bostrom, Butler, Latour, Morton) — 2026-09-30 |
| `D_Oeuvres/` (par livre) | ✅ **85 œuvres** — 14 fondatrices (Phase 3+7), 5 de la série S1 d'octobre (Montesquieu, Camus, Plotin, Bacon, Ockham), puis *Apophthegmes de Diogène* (02-11) ; **série S1 : 5/12** au 05-11 (*Nouveau Christianisme*, *Les Origines de la France contemporaine*) |
| `E_Concepts/` | ✅ **102 concepts** (51 à l'état du 10-09) ; couverture concept ↔ œuvre **100 %** |
| `F_Auteurs_Contemporains/` | ✅ **7 fiches** : Stiegler (fiche pilote, 113 l.), Haraway, Césaire, Mbembe, Said, Nussbaum, Sloterdijk |

### Points de vigilance

- **Git** : ✅ Phase 0 (sécurisation) déjà commitée (`7bceeb9`) — les fiches XXIe et `07_Contemporain/periode.md` sont protégées. Penser à committer chaque phase terminée.
- **`wiki/`** (format Karpathy-wiki) : ✅ ingests Socrate, Fichte, **Anselme, Aristote** — les 2 derniers committés le 2026-09-10 (`adc1036`) **après nettoyage des fuites LLM** (3 fiches réparées, contenu dupliqué dédoublé, liens nus normalisés en chemins complets sur 29 fiches, résumés d'index régénérés, tags `person` ajoutés). 15 entités, 25 concepts, 4 sources ; index et log cohérents. Toujours **hors-arborescence** ; Phase 5 **terminée** : décision = **convertir**, 4 familles committées (`cc933cf`, `1ef2806`, `c6f672d`, `680dac5`) — cf. [wiki/liaison_plan](./wiki/liaison_plan).
- **Profondeur hétérogène** : ✅ **soldée** — `depth_metrics.py` → **0 fiche sous seuil** (cibles : 80 lignes pour un penseur cité ≥ 8 fois, 70 pour une œuvre citée ≥ 3 fois, 45 pour un concept cité ≥ 8 fois). ⚠️ chaque nouveau lien entrant peut faire basculer une fiche sous la cible : la compléter dans le même lot (cf. `Isaac_Newton` le 31-10, `Determinisme` le 05-11).

---

## 🔜 Priorités (ordre d'exécution)

### ✅ Série S1 — CLOSE : les œuvres des penseurs qui n'en ont pas (12/12)

- **12 fiches d'œuvre en six semaines** : `Principes_connaissance_humaine_Berkeley` (31-10),
  `Discorsi_Galilee` (31-10), `Apophthegmes_Diogene` (02-11), `Nouveau_Christianisme` (05-11),
  `Les_Origines_de_la_France_contemporaine` (05-11), `First_Principles_Spencer` (05-11),
  `Pragmatism_James` (13-11), `Essence_du_christianisme_Feuerbach` (15-11),
  `Giordano_Bruno` (16-11), `Jean_Bodin` (24-11),
  `System_des_transzendentalen_Idealismus_Schelling` (25-11), `Parmenide` (01-12).
- **Deux fois, le motif « secondaires assumées » est tombé** (Schelling en 1800, Parménide en 1887) :
  le primaire était collationnable. La leçon est consignée dans `VERIFICATION.md` et dans la file.
- **Couverture** : de 48 % à **99/170 (58 %)** au maillage, **86/170 (50 %)** au sens strict.
- **Suite** : creusements (`Malebranche`, `Xenophon`), arbitrage de nomenclature des œuvres,
  affichage du compteur strict dans la porte. Voir `NOW.md` § « File immédiate ».

> ### ✅ K1 (clos) (backlog §5) : Philo de la technique / IA
>
> **Lot 1 de K1 — les 5 fiches nouvelles/déplacées à ≥ 85 lignes — est FAIT
> (2026-10-05)** : [[C_Philosophes/Simondon|Simondon]] 96 l. (`7aaa15b`, `f7df920`),
> [[C_Philosophes/Thales|Thalès]] 93 l. (`f7df920`), [[C_Philosophes/Heraclite|Héraclite]] 85 l. (`b6e34c0`),
> [[C_Philosophes/Parmenide|Parménide]] 85 l. (`180c078`), [[C_Philosophes/Empedocle|Empédocle]] 85 l. (`20852d6`).
> Les 4 pré-socratiques avaient été rapatriés dans `C_Philosophes/` en `1430e50`.
> `verify_links.py` : 0 lien cassé, 0 fuite ; contrôle bidirectionnel : 1 seule
> manquance, l'asymétrie intentionnelle Shankara → Plotin.
>
> **✅ K2 FAIT (2026-10-08, `dbbe3e0`)** — les 9 concepts des 3 courants neufs de `07` sont fichés
> (`Différend`, `Modernite_liquide`, `Communs`, `Post-verite`, `Hyperobjet`, `Anthropocene`,
> `Performativite`, `Intersectionnalite`, `Heteronormativite`), chacun avec ses retours hubs.
> **Complément (2026-10-08)** : les 6 retours **concept→penseur** manquants ont été posés
> (Morton · Hardt & Negri · Lyotard ×2 · Bauman · Baudrillard) — le tour complet de
> bidirectionnalité ne remonte plus que l'asymétrie voulue `Shankara→Plotin`.
> **✅ K4 FAIT (2026-10-08)** — profondeur du XXe siècle :
> - **courant neuf** `06_Xxe_Siecle/Philosophie_du_Langage/` : le tournant linguistique, ses deux versants
>   (analytique et structuraliste), les figures fichées (Russell, Wittgenstein, Lacan, Derrida, Deleuze),
>   l'héritage ; retour de courant posé dans Russell, Wittgenstein, Deleuze, Derrida et Lacan.
> - `06_Xxe_Siecle/periode.md` : §III complété (« Le tournant linguistique et son versant français »),
>   checklist « À compléter » soldée (4 liens posés ; `E_Concepts/Pouvoir` = **dette**, non fiché).
> - **notes de dossier approfondies** : Lacan 23→57 l., Derrida 22→51 l., Deleuze 20→45 l.
>   (œuvres, concepts, débats et postérité ajoutés ; `## Hubs` + concepts associés posés).
> - `07_Contemporain/Postmodernisme` : lien vers le nouveau courant (réciprocité inter-courants).
> **✅ PROFONDEUR TERMINÉE (2026-10-08) — 42/42 fiches ≥ 85 lignes, plus aucune fiche courte** :
> batch 1 — Jameson 45→85, Vattimo 46→85, Rorty 46→85, Baudrillard 52→88 ;
> batch 2 — Épicure 49→88, Diogène 50→86, Pyrrhon 50→85, Saint-Simon 49→85, Fourier 50→86, Bodin 50→87 ;
> batch 3 — Hobbes 50→90, Locke 52→89, Berkeley 49→90, Rawls 49→87, Renouvier 52→91, Green 52→89, Soloviev 52→85 ;
> batch 4 — Peirce 51→85, Renan 51→86, Kierkegaard 51→88, Merleau-Ponty 52→89 ;
> batch 5 — Russell 52→93, Habermas 53→97, Spencer 53→86, Husserl 53→90, Kuhn 53→86 ;
> batch 6 — Bakounine 53→86, William James 53→87, Arendt 55→89, Wittgenstein 55→90, Foucault 56→98 ;
> batch 7 — Antisthène 78→85, Ramée 78→85, Bacon 80→87, Helvétius 80→87, Machiavel 80→87, Bruni 81→88 ;
> batch 8 — Aristote 82→90, Fichte 83→90, Diderot 83→90, Anselme 84→90, Bruno 84→91.
> **Rectifications factuelles au passage** : dates et lieux de Habermas, Russell, Bakounine ;
> œuvres inventées (Rawls, Arendt, Wittgenstein, Kuhn, Bruni, Machiavel) ; doublons et coquilles
> (Husserl, Ramée) ; citations fautives (Kuhn, Machiavel, Fichte).
> **✅ K3 FAIT (2026-10-08, 2 commits)** — `F_Auteurs_Contemporains/` : **Haraway** 85 l., **Césaire** 87 l.,
> **Mbembe** 85 l., **Said** 86 l., **Nussbaum** 88 l., **Sloterdijk** 85 l. créés ; **Stiegler** 77→113 l.
> **Retours posés dans le même lot** : Morton, Latour, Butler (×2), Foucault (×3), Sartre, Marx, Hegel (×2),
> Beauvoir (×2), Arendt (×2), Vico, Aristote, Rawls, Mill, Green, Nietzsche, Heidegger, Diogène, Habermas.
> **Dette signalée** : `A_Grege_Traditions/Moyen_Orientale/` n'a pas de `periode.md` (contrairement à `Africaine/`).
> **Prochain lot : dettes Bergson/Wiener** — ✅ **FAIT (2026-10-08, 1 commit)** :
> fiche de courant [[05_XIXe_Siecle/Spiritualisme/Spiritualisme|Spiritualisme français]] (78 l.),
> fiche de courant [[06_Xxe_Siecle/Cybernetique/Cybernetique|Cybernetique]] (74 l.),
> concepts [[E_Concepts/Duree/Duree|Durée]] (42 l.), [[E_Concepts/Elan_vital/Elan_vital|Élan vital]] (49 l.),
> [[E_Concepts/Intuition/Intuition|Intuition]] (43 l.), œuvres
> [[D_Oeuvres/Matiere_et_memoire_Bergson/Matiere_et_memoire_Bergson|Matière et mémoire]] et
> [[D_Oeuvres/Cybernetics_Wiener/Cybernetics_Wiener|Cybernetics]]. Retours posés dans Bergson, Wiener,
> Renouvier, Simondon, Merleau-Ponty, Heidegger, Spinoza, Kant, Bostrom, Platon.
> ~~**Reste en backlog (non demandé par la campagne)** : concepts `Pouvoir` et `Nature`, **Huelseley** (orthographe à confirmer),
> fiche de tradition `A_Grege_Traditions/Moyen_Orientale/periode.md`, fiches penseurs du spiritualisme (Maine de Biran, Ravaisson, Boutroux).~~
> ✅ **TOUT FAIT (2026-10-12, 4 commits)** : `Pouvoir` + `Nature` (`2589a92`) · `Moyen_Orientale/periode.md` + dette Said (`3b0b16f`) · **Julian + Aldous Huxley** (Huelseley confirmé, `a0679eb`) · **Maine de Biran, Ravaisson, Lachelier, Boutroux** (`5cd1d55`). **Backlog restant : K6 (`D_Oeuvres`) et K5 (traditions).**
> **Pas de batch de subagents sans accord explicite.**
> **Ensuite : K3** (`F_Auteurs_Contemporains/` : Haraway, Césaire, Mbembe, Said, Nussbaum, Sloterdijk)
> et les **dettes Bergson/Wiener**. **Pas de batch de subagents sans accord explicite.**
>
> ### ✅ Phase 6 (backlog clos) : fiches de courant des sous-dossiers vides
>
> **11/11 faites** : `02/Patristique/Patristique`, `04/Rationalisme/Rationalisme`, `02/Scolastique/Scolastique`, `03/Humanisme/Humanisme`, `03/Philosophie_Politique/Philosophie_Politique`, `04/Empirisme/Empirisme`, `04/Lumieres/Lumieres`, `06/Existentialisme/Existentialisme`, `06/Phenomenologie/Phenomenologie`, `06/Philosophie_Analytique/Philosophie_Analytique`, `03/Science/Science`
> (retours bidirectionnels posés ; `verify_links.py` : 0 lien cassé, bidirectionnalité OK).
> Phase 6 terminée.

### Phase 0 — Sécuriser ✅ FAIT (`7bceeb9`)

Commit des fiches XXIe : Lyotard, Bauman, Hardt & Negri, Butler, Latour + `07_Contemporain/periode.md` + ce `TODO.md`. Travail réel désormais protégé (plus de risque d'écrasement).

### Phase 1 — Réseau de liens transversaux (cœur de la valeur) ✅ FAIT

L'objectif du projet est une base **« liée entre elle »**. 83 fiches existent ; le maillage est
le travail à plus haut rendu, sur du contenu déjà écrit.

**✅ Vague A FAITE (`26dc713`, vérifié)** : backlinks penseurs → hubs existants (concepts + disciplines) ajoutés sur **25/83 fiches** (38 liens). Chaque lien validé bidirectionnel avant ajout ; balises de provenance supprimées.

**✅ Suite Vague A FAITE (`31b9b0d`)** : Pascal → Existentialisme (nouvelle section « Précurseurs (XVIIe) » du hub) ; Saint-Simon, Fourier, Owen, Renouvier → Philosophie_Politique (hub enrichi : + Thomas More, + les 4). **~30/83 fiches reliées.**

**✅ Terminaison FAITE (2026-09-11)** — trois vagues, dans cet ordre :

- [x] **Axe chronologique** (`071415b`) : **74 fiches** reliées à leur note de période/courant, avec les retours manquants côté notes (Anselme, Ockham, Engels, Nietzsche, Thomas_More) ; 10 mentions nues converties en liens dans `05_XIXe_Siecle/periode.md`, 2 lignes de tableau complétées dans `02_Moyen_Age/periode.md`, 3 liens cassés réparés dans `06_Xxe_Siecle/periode.md` (Derrida, Deleuze, Lacan). **83/83 fiches** ont désormais au moins un lien hub.
- [x] **Graphe fiche↔fiche** (`6b6cb06`, `f37805d`) : **399 liens** créés — les noms en gras des sections « Liens avec d'autres philosophes » étaient du texte mort (le graphe penseur↔penseur passe de 0 arête à ~390), y compris les noms placés après un séparateur `↔`.
- [x] **Relations typées** (`c8b151a` pilote 10 fiches, `a45cf1c` + `f342281` généralisation) : **648 lignes** typées sur **83/83 fiches** — Continuité 260 · Influence 167 · Opposition 123 · Filiation 98. Taxonomie et format documentés dans [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE).
- [x] **Métrique** : **561 liens sortants** (concepts 54 · disciplines 25 · périodes/courants 96 · fiches 386) ; **aucune fiche sous 2 liens sortants** ; bidirectionnalité des hubs vérifiée à 100 % (0 cible cassée, 0 auto-lien, 0 fuite LLM, 0 lien `[[wiki/`).
- **Limite assumée, à lever en Phase 2** : un lien concept/discipline n'est posé que si le hub cite le penseur — **39/83 fiches** en ont un. Le reste (46 fiches) n'a qu'un lien de période/courant : c'est le vivier des 7 fiches-matières à créer.
- **Règle** : un lien = bidirectionnel pour les hubs (concepts, disciplines, périodes). **Entre penseurs, l'asymétrie est assumée** (décision utilisateur du 2026-09-11) : une relation d'influence ou de réception n'a pas toujours de contrepartie chez l'autre, et l'inventer serait écrire de l'histoire fausse.

### Phase 2 — Disciplines (7 fiches-matières) ✅ FAIT

Fiches de synthèse dans `B_Disciplines/`, chacune ancrée sur les penseurs déjà fichés (aucun
nouveau penseur créé) :

- [x] `Metaphysique/` — Être, substance, causalité (Platon, Aristote, Plotin, Augustin, Anselme, Thomas d'Aquin, Spinoza, Leibniz, Malebranche, Heidegger) — 10 penseurs
- [x] `Epistemologie/` — Connaissance, vérité, croyance (Socrate, Descartes, Locke, Berkeley, Condillac, Hume, Kant, d'Alembert, Comte, Peirce, Pascal) — 11 penseurs (Popper non fiché → exclu)
- [x] `Ethique/` — Morale, bien, vertu (Aristote, Kant, Mill, Nietzsche, Spinoza, Hobbes, Rousseau, Pascal, Kierkegaard, Thomas d'Aquin, Augustin) — 11 penseurs (Levinas non fiché → exclu)
- [x] `Logique/` — Raisonnement, validité (Aristote, Leibniz, Hegel, Russell, Wittgenstein) — 5 penseurs (Frege non fiché → exclu)
- [x] `Esthetique/` — Beauté, art, jugement (Platon, Kant, Schopenhauer, Hegel, Nietzsche) — 5 penseurs
- [x] `Philosophie_de_lEsprit/` — Conscience, mental, corps (Descartes, Spinoza, Brentano, Husserl, William James) — 5 penseurs (Ryle non fiché → exclu)
- [x] `Phenomenologie/` — Phénomène, perception, intentionnalité (Husserl, Heidegger, Merleau-Ponty, Sartre) — 4 penseurs
- Format : fiche-matière (question centrale, courants, penseurs liés → `C_Philosophes/`, concepts liés → `E_Concepts/`).
- **Métrique** : 50 liens sortants vers `C_Philosophes/` (tous avec retour bidirectionnel dans la fiche penseur), 22 liens concepts ; vérification automatisée : **0 lien cassé, 0 fuite `wiki/`**.
- **Note** : les retours bidirectionnels ne sont posés que sur les fiches **penseurs** (hub = discipline↔penseur). Les liens vers `E_Concepts/` depuis « Voir aussi » sont des références unidirectionnelles vers des fiches existantes (comme `Substance_ousia`, qui ne renvoie pas vers `Metaphysique`).

### Phase 3 — Œuvres fondatrices (lancer `D_Oeuvres/`) ✅ FAIT

**Le moule est prêt : [D_Oeuvres/_TEMPLATE](./D_Oeuvres/_TEMPLATE)**, et un exemple
complet existe : [`D_Oeuvres/Meditations_Descartes/`](./D_Oeuvres/Meditations_Descartes/) — **le
suivre à la lettre**, pas d'invention de structure.

**Nommage** : un sous-dossier par œuvre, nommé sans accents en camelCase/`_`
(ex. `Republique_Platon/`), contenant **un seul fichier `<Dossier>/<Dossier>.md`**
(ex. `D_Oeuvres/Republique_Platon/Republique_Platon.md`) — même convention que
`B_Disciplines/<D>/<D>.md` et `E_Concepts/<C>/<C>.md`.

**Liens (les DEUX conventions du dépôt — ne pas se tromper)** :

- **Auteur** : `[[C_Philosophes/<Auteur>|<Auteur>]]` (chemin depuis la racine du dépôt, sans `../`).
- **Période** : `[[0X_<Periode>/periode|<Periode>]]` (racine).
- **Concepts** : `[[E_Concepts/<C>/<C>|<C>]]` (racine ; dossier ET fichier homonymes).
- **Discipline** (si pertinent) : `[[B_Disciplines/<D>/<D>|<D>]]` (racine).

**Retour bidirectionnel obligatoire** : la fiche-œuvre cite l'auteur ⇒ ajouter un retour dans
la fiche penseur, à côté des autres hubs :
`- **Œuvre** → [[D_Oeuvres/<Dossier>/<Dossier>|<Titre>]] (<mots-clés>).`
(idem un retour dans la fiche `periode.md` si l'œuvre y est citée).

**Vérification avant de committer** :

```bash
python3 scripts/verify_links.py                    # liens : doit afficher « LIENS CASSÉS : AUCUN »
python3 scripts/verify_links.py --bidirectional D_Oeuvres   # + retours penseurs sur la phase en cours
```

Le script gère les deux conventions de liens (racine + relatifs). Avec `--bidirectional`, il exige
que **toute fiche non-penseur (œuvre, discipline, période) qui cite un penseur ait son retour dans
la fiche penseur** ; il ne signale pas l'asymétrie penseur↔penseur (voulue) ni les liens « Voir aussi »
vers concepts/disciplines (unidirectionnels). Cibler un dossier restreint le rapport à ce périmètre.

> ⚠️ **Piège période/antiquité** : il n'existe **pas** de `01_Antiquite/periode.md`. Pour les œuvres
> de l'Antiquité (Platon, Aristote), la fiche réelle est
> `[[01_Antiquite/Socrate_Platon_Aristote/periode|Antiquité]]`
> (comme le font déjà `C_Philosophes/Platon.md` et `Aristote.md`). Les périodes `02`→`07` ont bien
> un `periode.md` racine. Toujours vérifier l'existence avant d'écrire un lien de période.

Lancement avec 6 œuvres fondatrices :

- [x] `Meditations_Descartes/` — cogito, doute méthodique ✅ (exemple de référence)
- [x] `Republique_Platon/` — justice, cité, allégorie de la caverne
- [x] `Organon_Aristote/` (Logique) — syllogistique
- [x] `Ethique_Spinoza/` — substance, modes, éthique géométrique
- [x] `Genealogie_Morale_Nietzsche/` — ressentiment, morale des faibles
- [x] `Critique_Raison_Pure_Kant/` — conditions de la connaissance
- **Métrique** : 31 liens dans `D_Oeuvres/`, retours « **Œuvre** → » ajoutés dans les 5 fiches penseurs concernées (Platon avait déjà le sien) ; `verify_links.py` : **0 lien cassé, 0 fuite wiki/**, bidirectionnalité `--bidirectional D_Oeuvres` : OK.

Ensuite (2e vague) : Éthique_Nicomeacienne (Aristote), Confessions_Augustin, Summa_Theologiae (Thomas),
Essai_sur_la_connaissance_Hume/Empirisme, Critique_du_Jugement (Kant), Capital_Marx,
Etre_et_Temps (Heidegger), Structure_Revolutions_Scientifiques (Kuhn).

### Phase 4 — Dossiers vides → fiches pilotes ✅ FAIT

- [x] `A_Grege_Traditions/Africaine/` — fiche de tradition (`periode.md`) : sagesse orale, ethnophilosophie (Tempels, Kagame), ubuntu, critique (Hountondji, Oruka)
- [x] `A_Grege_Traditions/Moyen_Orientale/` — fiche pilote : Avicenne (→ Aristote, Thomas d'Aquin, Scolastique, Moyen Âge)
- [x] `F_Auteurs_Contemporains/` — fiche pilote : Bernard Stiegler (→ Derrida, Heidegger, Foucault, Marx, 07_Contemporain)
- [x] Compléter `Chinoise/` (Han_Feizi — légalisme) et `Indienne/` (Mahavira — jaïnisme, Shankara — Advaita)
- Chaque pilote respecte `_TEMPLATE.md` et crée ses liens vers l'existant (pas de fiche isolée).
- **Retours posés** : hubs (Metaphysique ×3, Ethique ×2, Philosophie_Politique, Scolastique, periode 02, periode 07) + penseurs (Aristote, Thomas d'Aquin, Descartes, Heidegger, Foucault, Marx, Plotin) ; `verify_links.py` : **0 lien cassé, 0 fuite wiki/**, bidirectionnalité OK.

### Phase 5 — Réintégrer `wiki/` ✅ FAIT

Le wiki Karpathy n'est pas un intrus : contenu philo réel (Socrate, Platon, Kant, Fichte, Anselme,
Aristote ; concepts : maïeutique, ignorance socratique, argument ontologique, eudaimonia, Tathandlung…).

- [x] Décision tracée : conversion (option a) — cf. [wiki/liaison_plan](./wiki/liaison_plan)
- [x] ~25 concepts wiki convertis en fiches `E_Concepts/` (nommage sans accents), liens bidirectionnels vers les fiches penseurs ; entités wiki sans fiche penseur (Xénophon, Abélard, Antisthène, Sophistes, Mort de Socrate) NON traitées (création de fiches penseurs = tâche séparée)
- Commits : familles **B** aristotélicienne (`cc933cf`), **A** socratique (`1ef2806`), **C** médiévale (`c6f672d`), **D** allemande (`680dac5`) — 25 fiches, 35 lignes de retour, plus la clôture (`TODO` + `liaison_plan`).

### Phase 7 — Enrichissement (vérifié 2026-09-15) ✅

- [x] **Étape 2** — 22 concepts 2e vague + 4 fiches penseurs (Xenophon, Abelard, Antisthene, Kuhn)
- [x] **Étape 3** — 8 œuvres 2e vague + retours bidirectionnels
- [x] **Étape 4** — Timothy Morton, Nick Bostrom, courant IA_Transhumanisme + retours
- [x] **Étape 5** — Valla + lien bidirectionnel Renaissance
- [x] **Étape 6** — Homogénéisation au fil de l'eau : enrichissement des 7 nouvelles fiches penseurs, corrections
- [x] **Vérification finale** — 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms

### Prochaines priorités (backlog ouvert)

> Le backlog complet des phases 5, 6 et 7 est clos : 11 courants, penseurs Renaissance (Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla), penseurs XXIe (Morton, Bostrom, IA/transhumanisme) et concepts 2ᵉ vague sont créés et commités. Restent les vrais creux :

- **[P1] Traditions non-occidentales** ✅ FAIT (`198bbb5`) — Mogobe Ramose (Africaine), Averroès + Al-Ghazali (Moyen_Orientale). Chinoise (3) et Indienne (3) déjà correctes.
- **[P2] Liens bidirectionnels restants** ✅ FAIT (`db03088`) — `06_Xxe_Siecle/Phenomenologie/Phenomenologie.md` cite Heidegger & Sartre, retours ajoutés dans leurs fiches.
- **[P3] Profondeur hétérogène** ✅ **FAIT** (`8d75dd4` + batch 3) — 10 fiches enrichies (Anselme 57→85, Antisthene 54→86, Camus 54→95, Rousseau 54→123, Morton 54→84, Butler 55→96, Bostrom 55→94, Thomas_Aquin 55→88, Latour 56→102, Valla 56→83) ; liens cassés nettoyés, `verify_links.py` → 0. Les ~29 fiches restantes (54-79 l.) ont été traitées au batch 3 ; `depth_metrics.py` → **0 sous seuil** au 05-11.
- **[P3] Batch 3** ✅ **FAIT** — 29 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) ; liens cassés corrigés (Kropotkine, Savonarole, Philologie, Rhétorique, Economie_Politique, Epistémologie accent, Plotin ../../) ; `verify_links.py` → 0 lien cassé. Toutes les fiches ≥ 85 lignes.

#### Priorités ouvertes (détaillées et chiffrées dans [PLAN](./PLAN) §2 et §5)

- **[N]** Session « Angoisse existentielle » ✅ FAIT (2026-10-19) — concept `Angoisse_existentielle` créé et séparé de `Angoissee` ; les trois fiches stoïciennes et leurs quatre œuvres comblent une dette ancienne. Voir [PLAN](./PLAN) §12.

- ~~**[P0] Commiter les 7 fichiers du 30/09**~~ ✅ FAIT (`6242b6a` + `.gitignore` `295c1ee`) — `PLAN.md` §1.
- ~~**[P1] Refermer le maillage des 3 courants neufs**~~ ✅ FAIT (`31791cb` B1.a + `f3fa1db` B1.b) — Lyotard/Bauman ≥ 85 lignes avec `## Hubs` ; 6 retours discipline→penseur posés.
- ~~**[P2] Décider l'unification du style de liens**~~ ✅ FAIT (`69ccadd`) — **option (a) : tout en style racine**. 340 wikilinks `[[../..]]` + 153 liens markdown `.md` convertis dans 89 fichiers via `scripts/unify_links_root.py` (conversion sémantique, alias préservés). `PLAN.md` §3 clos.
- **[P3] Arbitrage stratégie** ✅ TRANCHÉ (`2026-10-05`) — **corpus d'abord**. La roadmap est fusionnée dans `main` (`strategie/`, `737aaf5`), consultable mais non adoptée ; worktree supprimé.
- **K5 TERMINÉ** (`2026-10-13`) : 8 traditions non-occidentales complètes + 4 fiches penseurs.
- **K6 TERMINÉ** (`2026-10-13`) : 26 œuvres dont 3 enrichies (Beauvoir, Sartre, Marx).
- **E_Concepts/ enrichi** (+7 concepts : Travail, Temps, Conscience, Inconscient, Mémoire, Mort, Refoulement, Idée, Matière, Libre arbitre, Espace, Savoir, Vérité) + 5 fiches penseurs support (Jung, Lacan, Proust, Kierkegaard, Stiegler, Laplace, Arendt).
- ~~**Prochain lot : Lot 4** — Concepts : Beauté/Esthétique, Néant, Substance.~~ ✅ **FAIT** — les trois concepts existent (`Beaute_Esthetique`, `Neant`, `Substance_ousia`) ; le lot ouvert est désormais la **série S1** (voir « ▶ En cours » plus haut).
- ~~**[P4] 12 manquances préexistantes**~~ ✅ FAIT (`8a75c73`) — retours posés (Kant ×7 dont Critique_Jugement en `**Œuvre**` + Figures fichtéennes en Liens/concepts ; Schopenhauer ×2 ; Beauvoir → courant 06 ; Thomas → E_Concepts/Scolastique) ; `06_Xxe_Siecle/{plan,Axe2_Intro}.md` archivés dans `notes/`. `Shankara→Plotin` = asymétrie **voulue**, laissée telle quelle.

> Vérifier avant chaque commit : `python3 scripts/verify_links.py` (doit afficher « LIENS CASSÉS : AUCUN »).
> Vérifier après chaque création de fiche : `python3 scripts/verify_links.py --bidirectional <dossier>`.

---

## 📏 Métrique de fin de projet

- Zéro dossier vide (hors `notes/` · `textes/` · `commentaires/`) — ✅ **atteint** : tous les sous-dossiers « courants » sont remplis → Phase 6 terminée (**11/11 faits** : Patristique, Rationalisme, Scolastique, Humanisme, Philosophie_Politique, Empirisme, Lumieres, Existentialisme, Phenomenologie, Philosophie_Analytique, Science)
- Toute fiche ≥ 2 liens sortants — ✅ **atteint** (137 fiches `C_Philosophes/` ; contrôle refait au 05-11)
- Bidirectionnalité — ✅ pour les hubs (concepts, disciplines, périodes, œuvres) : **0 manquante** mesurée le 05-11 (`verify_links.py --bidirectional`) ; asymétrie assumée entre penseurs (cf. Phase 1) et entre fiches de tradition (`Shankara → Plotin`, documentée dans la fiche)
- `D_Oeuvres/` ≥ 6 œuvre fondatrices — ✅ **atteint et dépassé** : **85 œuvres** au 05-11 (Phase 3+7, puis séries S1)
- `wiki/` réintégré ou archivé avec décision tracée — ✅ réintégré (Phase 5)
- 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms — ✅ **atteint** (mesure du 05-11 : 407 fichiers, 7 216 liens, 0 cassé, 0 fuite `wiki/`)

## 🧭 Conventions (rappel)

- **Fiches** : modèle [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) — les quatre types de relations entre penseurs (Filiation · Influence · Opposition · Continuité) y sont documentés.
- **Dossiers** : camelCase / `_`, **pas d'accents**, ordre alphabétique (sauf README).
- **Chaque fiche créée** : liens bidirectionnels dès la création (pas de fiches isolées).
- Ce `TODO.md` est mis à jour à chaque coche + ligne « Dernière mise à jour » en tête.

## 🔀 Fusion de la lignée de septembre (2026-10-27)

Ce dépôt local n'avait **jamais** été relié au distant `soloofboom/Philo` (aucun remote). Les deux
lignées, issues du même fork du **2026-09-16** (`a228682`), avaient divergé :
**82 commits locaux** (creusements et fact-checks du 19 au 28 septembre) contre **142 commits
distants** (séries Profondeur, R1–R7, œuvres, concepts, index, outillage). Fusion effectuée le
2026-10-27 sur `main` :

- **60 fiches en conflit** résolues par une règle unique : version **locale** conservée si elle
  portait un `Fact-check` ou si elle était la plus développée (**34 fiches**) ; version **distante**
  sinon (**22 fiches**). Les versions écartées restent dans l'historique git ; l'état local du
  28 septembre est conservé sur la branche `sauvegarde/main-local-20260928`.
- **Docs, hubs, œuvres, concepts, index** : version distante conservée (état octobre).
- Trois liens cassés par le mélange des nommages ont été corrigés (`Pierre_de_la_Ramee`,
  `Guillaume_Bude`).
- **Mesures après fusion** : 397 fichiers, **6 887 liens**, **0 cassé**, **0 fuite `wiki/`**.

### Nettoyage consécutif (2026-10-27, même session)

Les dettes constatées après la fusion ont été **soldées** :

| Dette | Avant | Après | Commit |
|---|---|---|---|
| Retours bidirectionnels manquants | 148 | **0** | `6932b84` (36 fiches, +148 liens) |
| Artefacts non latins / jointures | 33 | **0** | `cc51377` (28 fragments réparés) |
| Concepts sous le seuil de profondeur | 3 | **0** | `c4ae50d` (Épochè 53 l., Idéalisme subjectif 53 l., Tathandlung 51 l.) |
| Avertissements de citation | 50 | **0** | `ba78bd8` (attribution avant citation reconnue + 3 corrections) |

### Rattrapage de la fusion (2026-10-28)

La fusion du 27-10 conservait **une version par fiche** sans réinjecter les apports de l'autre
lignée : **38 fiches sur 61** avaient perdu au moins une section (les deux lignées n'utilisaient pas
le même gabarit — local : *Citations marquantes*, *Influences*, *Courant*, *Postérité*, *Hubs*,
*Concepts associés* ; distant : *Portée et limites*, *Positions et débats*, *Idées clés —
développement*, *Repères de lecture*).

- **88 sections réinjectées dans 37 fiches** (`5ce4129`), puis replacées dans l'ordre canonique.
- Exclues volontairement : « Idées clés — développement » (doublon) et variantes mal titrées.
- Défauts ramenés par les contenus de septembre, corrigés : 1 lien cassé (`Guillaume_Bude`),
  4 fragments hallucinés (`ты`, `哥哥`, `一对一`), 2 citations non attribuées (Rawls, Russell),
  7 coquilles dans la « Postérité » de Husserl.
- ⚠️ **À relire** : ces sections proviennent des versions de septembre et n'ont pas toutes la
  densité de sourcing des fiches revues — une passe de copy-edit reste utile.

- Les artefacts étaient de vrais défauts de contenu : fragments chinois, russes et anglais
  hallucinés dans les fiches creusées en septembre (« 才会有 », « 稳固 », « философия »,
  « 社会中 », « 科学 », « secretary », « friendship »…), plus « .gen malin » pour « génie malin »
  chez Descartes.
- `citation_check.py` reconnaît désormais l'attribution placée **avant** la citation (style
  dominant du coffre) ; deux autres corrections de fond : citation écartée d'Engels marquée
  « non retrouvée », et URL `hdl.handle.net` passée en HTTPS chez Taine.
- **Reste ouvert** : couverture œuvre ↔ penseur — programme éditorial de long terme, non bloquant.
  **Premier lot livré** (`e16f4ee`, 2026-10-27) : 5 fiches d'œuvres pour les penseurs les plus
  cités qui n'en avaient aucune — *De l'esprit des lois* (Montesquieu), *Le Mythe de Sisyphe*
  (Camus), *Ennéades* (Plotin), *Novum Organum* (Bacon), *Somme de logique* (Ockham) —
  **68/160 → 73/160 (42 % → 45 %)**, 80 fiches d'œuvres. `depth_metrics` et `citation_check`
  sortent **0** ; `verify_links.py` : 402 fichiers, 7 088 liens, 0 cassé, bidirectionnalité OK.
