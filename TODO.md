# TODO — Projet Philo

> **Source de vérité unique** du projet (registre d'avancement + feuille de route).
> Structure de référence : [`README.md`](./README.md) · Modèle de fiche : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
> Dernière mise à jour : **2026-09-28** — ⚙️ **docs (après remesure)** : le protocole de recherche
> était faux sur deux points et les compteurs du 10-09 étaient périmés. Corrigé : `de.wikisource.org`
> **est accessible** (le claim « inaccessible » venait d'un `/api.php` au lieu de `/w/api.php`, qui
> rend un 404 de 16 octets, **et** des pages-racines Wikisource qui ne contiennent que le menu) ;
> 2 consignes de revue redressées (`Machiavel` **a bien** une section `## Postérité` à la l. 48 — ne
> pas l'« ajouter » ; `.worktrees/` **déjà** retiré) ; état des lieux remesuré (**52** concepts et non
> 51, dossiers `02`-`07` plus « vides », 11 .md dans `01_Antiquite`) ; **3ᵉ angle mort de mesure
> découvert** : `verify_links.py` ne parse que `[[…]]`, donc **114** liens Markdown `[x](../…)` de
> fiches de période échappent au contrôle **et au compteur des 39 retours bidirectionnels**
> (résolus à la main ce jour : 0 cassé) ; corpora des 5 revues localisés et chiffrés dans
> [`VERIFICATION.md`](./VERIFICATION.md). **Puis** chantier **A — relecture / fact-check de la dette de revue**, **2/7 faits** : `Plotin` ✅ `b1e8ee0` (132→141 l.), `Giordano_Bruno` ✅ `a028c78` (124→131 l. — 8 citations recontrôlées : 4 collationnées sur l'italien de l'éd. Gentile 1925 — p. 249, 264, 304, 338, 340, 405 — et 4 reproduites par la SEP ; correction majeure : « L'univers est donc un, infini et immobile » était un **montage de trois passages**, et « tirer les contraires » un pluriel indu ; biographie fixée au jour près — novice 15 juin 1565, licence juillet 1575, 14 janvier 1599 Bellarmin/Tragagliolo, torture refusée le 9 septembre 1599, 20 janvier 1600 consignation, sentence lue le 8 février, exécution à l'aube du 17 février ; postérité enrichie : Mersenne *L'Impiété des déistes* I.10, Franckenberg *Oculus sidereus* 1644, Hegel « a sense of indwelling spirit ») — les **7 citations du bloc ont été retrouvées mot à mot dans Bouillet** (I.1.8, I.3.4, I.6.8 avec p. 111, IV.8.8, V.1.6, VI.9.3, VI.9.9), I.6.8 collationnée avec MacKenna (« *"Let us flee then to the beloved Fatherland"* ») ; **attribution « *Odyssée* XX.269 » retirée, faute d'attestation** — l'apparat de Bouillet sur le livre VI ne mentionne ni Homère, ni Ulysse, ni l'*Odyssée*, et le vers que Porphyre (*VP* 22.27) rattache à ce thème du *nostos* serait ***Odyssée* V, 399** (source secondaire non collationnée, consignée comme piste) ; **Postérité enrichie de 4 mentions textuelles** relevées dans l'apparat de Bouillet : Augustin *Cité de Dieu* X, 17 (trad. Saisset t. II p. 166) qui **recite I.6.8** et le retourne en *assimilatio Deo* (→ *Théétète* 176b), Proclus *Theol. Plat.* II, 11 p. 106, Syrianus *in Metaph.* f. 6 (Venise 1558) sur I.6.2, *Confessions* IV, 13 + *De Vera Religione* 38 ; **une sur-évaluation de la fiche est corrigée** : le pied de bloc annonçait une collation avec Henry–Schwyzer, jamais faite (édition inaccessible) → remplacée par l'état réel de la vérification. ⚠️ **La note du 27-09 « `Plotin` (1 citation) » était une erreur de mesure : la fiche en contenait déjà 7** — le registre conserve la phrase telle quelle, cette ligne en trace la correction. **Outillage réparé** (hors dépôt, `~/.pi/agent/web-search.json`, sauvegarde `.bak-20260928`) : `summaryModel` était **mort** (`ornith-1.5-35b-a3b-abliterated-mlx` absent de tout registre, LM Studio éteint) → `minimax/MiniMax-M2.7:low`, testé et fonctionnel ; `npm:@ollama/pi-web-search` **désinstallé** (tools homonymes `web_search`/`web_fetch`, `localhost:11434` codé en dur ignorant `OLLAMA_HOST`, pas de `queries`/`responseId`/`workflow`) ; protocole d'usage ajouté dans [`VERIFICATION.md`](./VERIFICATION.md) — le provider `ollama` n'était pas « faible », il **noyait** la sortie (un seul résultat = ~1 000 000 o d'OCR `archive.org/stream`, triple comptage des miroirs `sacred-texts`/`scrape`/`plzhalp`, lignes « Source » écrasées par la coupure à 50 KB). Mesures après la revue n°1 : **3288 liens, 0 cassé, 0 fuite `wiki/`, 39 retours manquants (inchangés)**. Dette de revue restante, dans l'ordre : `Fichte` 124, `Galilee` 120, `Feuerbach` 118, `Taine` 117, `Machiavel` 110) · **2026-09-27** (merge du batch du jour sur `main` `2f97f89`, après **reprise à froid du lot du 2026-09-23** `eb67414` — 11 fichiers modifiés depuis 4 jours et jamais commités, qui bloquaient le merge ; arbitrage de Jean-Christophe : la version du 27-09 fait foi pour les 4 fiches en recouvrement, la version du 23-09 reste dans l'historique. **7 fiches du lot du 23-09 sont creusées mais NON relues** : `Plotin` 132, `Giordano_Bruno` 124, `Fichte` 124, `Galilee` 120, `Feuerbach` 118, `Taine` 117, `Machiavel` 110 → **dette de revue ouverte** ; `Plotin` (1 citation) et `Galilee` (4) sont les plus fragiles. Nouveau filtre « déjà creusé ? » documenté : `## Postérité` présent + ≥ 12 idées clés. Restes à creuser : `Simone_de_Beauvoir` (89 l.) en chef de file, puis `Francis_Bacon`, `Jean_Bodin`, `Charles_Fourier`, `Hannah_Arendt`, `Pyrrhon`, `Condillac`, `Guillaume_d_Ockham`. Après merge : 3287 liens, 0 cassé, 39 retours manquants) · **batch 4 workers, branche `feat/auto-20260927-8c0c2d44`, workers sans commit — commits de l'orchestrateur : **Marsile_Ficin** ✅ 95→124 `4007263`, **Habermas** ✅ 60→124 `e043580`, **Merleau-Ponty** ✅ 60→134 `0b05457`, **George_Berkeley** ✅ 61→125 `8169d4c` ; **40 citations dont 40 attestées**, 12 citations non localisables retirées ; **9 corrections factuelles majeures**, dont la date de décès d'Habermas (14 mars 2026, Starnberg — l'ancienne fiche portait « 17 avril 2024, Bonn »), la naissance de Merleau-Ponty (Rochefort-sur-Mer, pas Nantes) et l'évêché de Berkeley (Cloyne 1734, aucun évêché d'Auckland dans les sources) ; docs refreshées le même jour (`88025fb`, doc pure) ; verify_links : **0 cassé, 3277 liens** (+183), 39 retours manquants inchangés ; **42 creusements** au total) · **docs refresh (même jour)** : `AGENTS.md` — nouvel « État au 2026-09-27 », retours 40 → **39**, **piège de mesure `rank_philosophes.py` documenté** (les fiches déjà creusées puis compactées — Kant 94 l., Descartes 99, Spinoza 83, Locke 76, Thomas d'Aquin 98, Husserl 87, Kierkegaard 83, Érasme 90 — remontent en tête du classement : ne pas les re-creuser, toujours recouper avec le tableau de `PLAN.md`) ; `PLAN.md` — file d'attente remesurée ; mesures : 0 lien cassé, 3094 liens, 39 retours manquants, `main` aligné sur `531aec7`, aucun travail en suspens) · **2026-09-22** (batch 5 ×5 workers : **Schopenhauer** ✅ 91→131 `682c78a`, **Engels** ✅ 98→118 `9e0acfa`, **Petrarque** ✅ 86→122 `f63840e`, **Camus** ✅ 91→132 `11ad7b2`, **Thomas_More** ✅ 94→130 `7084993` ; retours 40→39 ; batch 4 : **Montesquieu** ✅ `6c82123`, **Pascal** ✅ `a547e68`, **Diderot** ✅ `fa3d468` ; merges clos des 10 creusements hors-branche, cherry-picks Descartes `07ddedf` + Kierkegaard `06aa360` ; batch 3 : **Socrate** `b06a51c`, **Foucault** `9b437dd`, **Saint_Simon** `b68d34c` ; verify_links 0 cassé ; audit Aristote clos `e1f9cdb`) · **2026-09-20** (batch 5 agents — Leibniz ✅ (100→130, 6028694), Anselme ✅ (84→122, 227a1e7), Voltaire ✅ (90→120, bdf4b75), Epicure ✅ (63→102, eae354a), Erasme ✅ (14→90, 5659092) — verify_links: 0 cassé, 2530 liens) — **4 fiches de courant créées** sous `01_Antiquite/Ecoles_hellenistiques/` : `Stoicisme/`, `Epicurisme/`, `Cynisme/`, `Scepticisme/` [lignées complètes : Chrysippe, Lucrèce, Cratès, Sextus Empiricus…] + **fiche concept `Ataraxie` créée** ; `periode.md` parente mise à jour : table avec colonne fiches de courant, checklist « À compléter » 3/3 cochée ; mention périmée « à créer » nettoyée chez `Socrate_Platon_Aristote` ; `verify_links.py` : 0 lien cassé, 2405 liens). Audit fact-check **Platon** (skill `philo-verify`) : 4 corrections posées [navire → Rép. VI ; gardiens → argent ; Éros → fils de Poros **et de Pénia** ; Apologie → rédaction années 390] + 10 idées clés approfondies, 12 liens ajoutés. Batch 5 (24 fiches courtes) fait, passées de 49-53 à 50-65 lignes). Creusement **Aristote** (2026-09-19) : **80 → 141 lignes** — biographie développée (Académie, exils, Lycée, fuite de 323), table d'œuvres complétée (Organon, Physique, De l'âme, Politique, Rhétorique…), **13 idées clés** (hylémorphisme, acte/puissance, non-contradiction, intellect agent, eudaimonia, zoon politikon, moteur immobile, organisation du savoir), section **Postérité / Héritage** (Andronicos, Avicenne/Averroès/Al-Ghazali, Thomas, Ockham, Galilée, Brentano/Husserl/Heidegger/Arendt), **19 liens typés** penseur↔penseur (+ 1 lien période), `## Hubs` + `## Concepts associés` ; retour bidirectionnel posé pour la fiche `Epicurisme` ; `verify_links.py` : 0 lien cassé). **Docs de reprise** (2026-09-19) : `AGENTS.md` créé (point d'entrée pour un agent qui reprend le dépôt : règles, commandes, état, prochaine tâche), `PLAN.md` réécrit (chantier « un philosophe à la fois », file d'attente mesurée, structure cible d'une fiche, checklist de sortie), `VERIFICATION.md` créé (protocole de fact-check : les 3 statuts de preuve, sources en ligne hiérarchisées, requêtes types, pièges connus), `scripts/rank_philosophes.py` créé (centralité = fiches citantes, **toutes formes de liens**). Correction de mesure : ma première estimation des renvois ne comptait que les liens `[[C_Philosophes/X|X]]` (wiki-racine) et sous-estimait tout — Kant passe de 28 à 40 renvois, Aristote de 39 à 40)

## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [`README.md`](./README.md) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-09-10 — ⚠️ **compteurs remesurés sur disque le 2026-09-28**)

| Zone | Statut réel |
| --- | --- |
| `C_Philosophes/` (par penseur) | ✅ **96 fiches** remplies, qualité homogène — de Thalès à Latour (+ Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla, Kuhn, Morton, Bostrom, Hardt & Negri, Butler, Xenophon, Abelard, Antisthene) |
| `01_Antiquite` | ✅ **11 .md** (mesuré) : pré-socratiques (4) + **4** fiches de période (`Socrate_Platon_Aristote`, `Ecoles_hellenistiques`, `Neoplatonisme`, `periode`) + **4** fiches de courant (`Stoicisme`, `Epicurisme`, `Cynisme`, `Scepticisme`, ajoutées le 19-09) |
| `02_Moyen_Age` | ✅ **3 .md** (mesuré) : `periode.md` + **2 fiches de courant** `Patristique/` et `Scolastique/` — la mention « `periode.md` seul » datait de 2026-09-10 |
| `03_Renaissance` | ✅ **4 .md** (mesuré) : `periode.md` + les 3 sous-dossiers courants **contenus** : `Humanisme/Humanisme.md`, `Philosophie_Politique/Philosophie_Politique.md`, `Science/Science.md`. ⚠️ **« CRÉÉS MAIS VIDES » est faux depuis la Phase 5/7** |
| `04_Modernite` | ✅ **4 .md** (mesuré) : `periode.md` + `Rationalisme/Rationalisme.md`, `Empirisme/Empirisme.md`, `Lumieres/Lumieres.md`. ⚠️ idem : **plus vides** (20 penseurs vivent dans `C_Philosophes/`) |
| `05_XIXe_Siecle` | ✅ 4 notes de courants (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`) + `periode.md` |
| `06_Xxe_Siecle` | ✅ **9 .md** (mesuré) : `periode.md`, `plan.md`, `Axe2_Intro.md` + **5 courants** (`Deleuze`, `Derrida`, `Lacan`, `Existentialisme`, `Phenomenologie`, `Philosophie_Analytique` — dont 3 dossiers de penseurs) ⚠️ (l'ancien plan « Axe 1/2/3 » du TODO est périmé) |
| `07_Contemporain` | ✅ **2 .md** (mesuré) : `periode.md` + `IA_Transhumanisme/IA_Transhumanisme.md`. Les **5 penseurs XXIᵉ sont bien dans `C_Philosophes/`** (`Jean-Francois_Lyotard`, `Zygmunt_Bauman`, `Hardt_et_Negri`, `Judith_Butler`, `Bruno_Latour`) **et `periode.md` les déjà lie** — mais en **Markdown relatif**, pas en `[[ ]]` : voir l'angle mort « 114 liens non contrôlés » de [`VERIFICATION.md`](./VERIFICATION.md). `Lyotard` n'apparaît que in prose (3 mentions, 0 lien) |
| `A_Grege_Traditions/Chinoise` | ✅ 3 fiches (Confucius, Laozi, **Han_Feizi** — légalisme) |
| `A_Grege_Traditions/Indienne` | ✅ 3 fiches (Siddhartha_Gautama, **Mahavira** — jaïnisme, **Shankara** — Advaita) |
| `A_Grege_Traditions/Africaine` | ✅ Fiche de tradition (`periode.md`) : sagesse orale, ethnophilosophie (Tempels, Kagame), ubuntu, critique hountondjienne |
| `A_Grege_Traditions/Moyen_Orientale` | ✅ Fiche pilote : Avicenne (essence/existence, Être nécessaire, homme volant) |
| `B_Disciplines/` (9 dossiers) | ✅ **9/9 remplies** : 2 historiques + **7 fiches-matières créées** (Phase 2) |
| `D_Oeuvres/` (par livre) | ✅ **14 œuvres** (Phase 3 : 6 fondatrices + Phase 7 : 8 2e vague) : Méditations, République, Organon, Éthique Nicomée, Éthique Spinoza, Généalogie Morale, Critique Raison Pure, Critique Jugement, Essai connaissance Hume, Capital Marx, Confessions Augustin, Summa Theologiae Thomas, Etre Temps Heidegger, Structure Revolutions Kuhn |
| `E_Concepts/` | ✅ **52 concepts** (mesuré : **52** sous-dossiers, **0** sans fiche homonyme) — le « 51 » du 10-09 datait d'avant la création d'**`Ataraxie`** (19-09). Composition : 4 + 25 (wiki, Phase 5) + 22 (Phase 7) + `Ataraxie` |
| `F_Auteurs_Contemporains/` | ✅ Fiche pilote : **Bernard Stiegler** (technique, pharmakon, psychopouvoir) |

### Points de vigilance

- **✅ ANOMALIE GIT LEVÉE (2026-09-22)** : les 10 creusements qui vivaient hors `main` ont été
  **mergés** dans la journée — `feat/auto-20260920-aeb21e90` (Leibniz `6028694`, Anselme `227a1e7`,
  Voltaire `bdf4b75`, Épicure `eae354a`, Érasme `5659092`) et `feat/auto-20260920-e05c586e`
  (Sartre `08793d1`, Montaigne `6ed4457`, Comte `6d350c9`, Mill `3363c31`, Wittgenstein `4d2df63`) ;
  conflits `TODO.md`/`PLAN.md` résolus en faveur de `main` ; worktree `.worktrees/` retiré.
  La 3e branche `feat/auto-20260919-135239c6` (supersédée) **n'a pas été mergée** : uniquement
  cherry-picks sélectifs — Descartes `07ddedf` (Postérité + 12 idées + citations AT) et correction
  Kierkegaard `06aa360` (concept d'ironie 1841 + retour Socrate) ; ses versions concurrentes de
  Kant/Hegel/Socrate/Leibniz sont inférieures ou équivalentes à celles de `main` — **ne pas merger**.
  **Leçon pour l'avenir** : à la fin d'un batch orchestre, merger la branche `feat/auto-*` sur `main`
  avant de clôturer (règle ajoutée à `PLAN.md` § prochain batch).
- **Git** : ✅ Phase 0 (sécurisation) déjà commitée (`7bceeb9`) — les fiches XXIe et `07_Contemporain/periode.md` sont protégées. Penser à committer chaque phase terminée.
- **`wiki/`** (format Karpathy-wiki) : ✅ ingests Socrate, Fichte, **Anselme, Aristote** — les 2 derniers committés le 2026-09-10 (`adc1036`) **après nettoyage des fuites LLM** (3 fiches réparées, contenu dupliqué dédoublé, liens nus normalisés en chemins complets sur 29 fiches, résumés d'index régénérés, tags `person` ajoutés). 15 entités, 25 concepts, 4 sources ; index et log cohérents. Toujours **hors-arborescence** ; Phase 5 **terminée** : décision = **convertir**, 4 familles committées (`cc933cf`, `1ef2806`, `c6f672d`, `680dac5`) — cf. [`wiki/liaison_plan.md`](./wiki/liaison_plan.md).
- **Profondeur hétérogène** : certaines fiches ≈ 40 lignes vs d'autres ≈ 200+. Homogénéiser au fil des retouches, pas d'atelier dédié.

---

## 🔜 Priorités (ordre d'exécution)

> ### 🎯 En cours — Phase 6 (backlog) : fiches de courant des sous-dossiers vides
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
- [x] **Relations typées** (`c8b151a` pilote 10 fiches, `a45cf1c` + `f342281` généralisation) : **648 lignes** typées sur **83/83 fiches** — Continuité 260 · Influence 167 · Opposition 123 · Filiation 98. Taxonomie et format documentés dans [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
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

**Le moule est prêt : [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md)**, et un exemple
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

- [x] Décision tracée : conversion (option a) — cf. [`wiki/liaison_plan.md`](./wiki/liaison_plan.md)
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
- **[P3] Profondeur hétérogène** ✅ **Batch 2 fait** (`8d75dd4`) — 10 fiches enrichies (Anselme 57→85, Antisthene 54→86, Camus 54→95, Rousseau 54→123, Morton 54→84, Butler 55→96, Bostrom 55→94, Thomas_Aquin 55→88, Latour 56→102, Valla 56→83) ; liens cassés nettoyés, `verify_links.py` → 0. Restent ~29 fiches entre 54-79 lignes à traiter en batches suivants.
- **[P3] Batch 3** ✅ **FAIT** — 29 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) ; liens cassés corrigés (Kropotkine, Savonarole, Philologie, Rhétorique, Economie_Politique, Epistémologie accent, Plotin ../../) ; `verify_links.py` → 0 lien cassé. Toutes les fiches ≥ 85 lignes.
- **[P3] Batch 5 — enrichissement fiches courtes ✅ FAIT (2026-09-19)** — 24 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) et contenus amplifiés : Épicure, Berkeley, Rawls, Russell, Saint-Simon, Fourier, Diogène, Foucault, Arendt, Bodin, Merleau-Ponty, Pyrrhon, Hobbes, Peirce, Renan, Habermas, Kierkegaard, Renouvier, Locke, T.H. Green, Soloviev, Wittgenstein, Bauman, Spencer. Liens relatifs corrigés (Bauman → absolu), décès Merleau-Ponty réparé. `verify_links.py` : 0 lien cassé, 0 fuite wiki/. Toutes passées de 49-53 à 50-65 lignes.
- **[P3] Platon — creusement en profondeur ✅ FAIT (2026-09-19)** — fiche passée de 109 à 122 lignes : idées clés approfondies (doctrine non écrite / principe du doublement, trois classes et paideia, mythe des métaux et navire) ; section `## Postérité / Héritage` (Whitehead « notes de bas de page à Platon », néoplatonisme Plotin/Proclus, Platonisme de la Renaissance [Ficin], platonisme britannique [A. E. Taylor, F. H. Bradley]) ; 2 citations ajoutées (philosophe-roi, mythe du navire) ; notes approfondies (argument du « troisième homme », tension mythe/dialectique). `verify_links.py` : 0 lien cassé.
- **[P3] Kant — creusement en profondeur ✅ FAIT (2026-09-19, commit `a8f2e26`)** — fiche passée de 83 à 94 lignes : section `## Postérité / Héritage` créée (idéalisme allemand, néokantisme — école de Marbourg [Cohen, Natorp] et du Sud-Ouest [Windelband, Rickert], Husserl, Rawls/Habermas, Derrida) ; 2 idées clés ajoutées (jugés synthétiques *a priori*, idées de la raison) ; biographie enrichie (53 ans de leçons de géographie, Querelle des philosophes 1798, Opus Postumum) ; 5 citations sourcées (numéros Stephanus/Bekker : AK V, 126 ; AK IV, §42/§43 ; épigramme KrP 2e éd., AK V, 13) ; la citation « se perdre elle-même » reclassée en paraphrase de la Dialectique transcendantale (KrB, B xvi) ; néokantisme « école de Vienne » retiré (nom inventé). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, 40 retours manquants (stable).
- **[Audit factuel] Aristote — citation « la nature ne fait rien en vain » corrigée ✅ FAIT (2026-09-19, commit `0ad4ed3`) — le numéro Bekker `De l'âme` III, **434a** était incorrect : le livre III de *De l'âme* finit vers 432b, et la page 434 de l'AA I tombe dans la section « *Geschichte und Naturbeschreibung* » (extraits de biologie), donc hors *De l'âme*. Remplacé par ***De Motu Animalium*** (cf. P.-M. Morel, « La nature ne fait rien en vain », *Philosophie antique*, 2016) — formule aussi dans *Génération des animaux*, II. Les 9 autres numéros Bekker de la fiche (`1253a`, `982b`, `1003a`, `431b`, `1106b`, `1098a`, `1166a`, `1045a`, `1096a`) sont confirmés. Phrase Hegel « la substance devenu sujet » (lignes 54 & 85) confirmée — *Phenoménologie de l'esprit*, « L'Absolu comme sujet ». `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`.
- **[P3] Aristote — creusement en profondeur ✅ FAIT (2026-09-19)** — fiche passée de 80 à 141 lignes (**penseur le plus cité du vault, à égalité avec Kant : 40 renvois** — mesure `scripts/rank_philosophes.py`, toutes formes de liens ; le chiffre de 39 initialement annoncé ne comptait que les liens wiki-racine) : biographie développée (vingt ans à l'Académie, exils d'Atarnée et de Lesbos, préceptorat d'Alexandre, fondation du Lycée en 335, fuite de 323 « pour épargner aux Athéniens un second crime contre la philosophie ») ; table d'œuvres complétée (Organon, Physique, De la génération et de la corruption, De l'âme, Éthique à Nicomaque, Politique, Métaphysique, Rhétorique, Poétique, zoologie) ; **13 idées clés** approfondies (substance et hylémorphisme, quatre causes, acte/puissance, syllogistique, principe de non-contradiction, âme forme du corps et connaissance, intellect agent/passif, eudaimonia et juste milieu, amitié et bonheur contemplatif, zoon politikon, moteur immobile, mimèsis/catharsis, organisation du savoir) ; section `## Postérité / Héritage` (Lycée après lui, Andronicos de Rhodes, Avicenne/Averroès/Al-Ghazali, Thomas d'Aquin, Ockham, Pomponazzi/Pierre de la Ramée, Galilée, Hegel, Brentano → Husserl, Heidegger, Arendt, renouveau de l'éthique des vertus) ; 11 citations sourcées ; **19 liens typés** penseur↔penseur (+ 1 lien période) ; `## Hubs` + `## Concepts associés`. Retour bidirectionnel posé côté Aristote pour la fiche de courant `Epicurisme` (qui le citait sans réciproque). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, retours manquants 41 → 40 (réciproque `Epicurisme` posée ; les 40 restants sont préexistants).
- **[P3] Hume — creusement en profondeur ✅ FAIT (2026-09-20, commit `48fb191`)** — fiche passée de 87 à 105 lignes : **13 idées clés** (ajoutées : Copy Principle, Hume's Fork, vertus naturelles/artificielles, sympathie, nuance manquante du bleu) ; section `## Postérité / Héritage` créée (Kant, école du sens commun [Reid], pragmatisme [James, Peirce], positivisme logique [Carnap, Ayer], philosophie analytique [Russell, Wittgenstein, Quine], philosophie des sciences [Popper, Goodman], Smith, utilitarisme [Bentham, Mill], morale contemporaine) ; **4 citations vérifiées** (T 1.1.1.7, T 2.3.3.4 SBN 415, T 3.1.1.27 SBN 469-70, EHU §12) ; 1 citation marquée « attribuée » (Bastille — source non identifiée) ; liens brisés corrigés (Nelson Goodman, Adam Smith, Induction — fiches inexistantes → texte annoté). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Hegel — creusement en profondeur ✅ FAIT (2026-09-20, commit `2e8b095`)** — fiche passée de 90 à 120 lignes : **13 idées clés** (ajoutées : substance devenue sujet §17-18 PhG, Aufhebung, négativité, aliénation, système encyclopédique, droit/morale/éthique) ; section `## Postérité / Héritage` créée (Marx/Feuerbach/Bauer, Kierkegaard, Schopenhauer, Nietzsche, Dilthey, Husserl, Heidegger, Adorno, Derrida, Kojève, Hyppolite, Taylor, Brandom) ; **5 citations vérifiées** (HW 7:24, Rechtsphilosophie Vorrede ; §20, §17-18 PhG Vorrede ; Leçons sur la philosophie de l'histoire) ; paraphrase « négatif/racine vivant » annotée comme condensation de §18. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Karl Marx — creusement en profondeur ✅ FAIT (2026-09-20, commit `2383b5a`)** — fiche passée de 89 à 114 lignes : **13 idées clés** (ajoutées : infrastructure/superstructure, travail abstrait, mode de production asiatique, dictature du prolétariat) ; section `## Postérité / Héritage` créée (IIe Internationale, Lénine, Rosa Luxemburg, Lukács, Korsch, Gramsci, Althusser, École de Francfort, Poulantzas, Harvey, études postcoloniales, écologie politique, Stiegler) ; **4 citations vérifiées** (MEW 3, S.5-7 ; MEW 1, S.378 ; MEW 23, S.788 ; Manifeste 1848) ; lien corrigé (Liberte/Liberté → Liberte/Liberte). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Heidegger — creusement en profondeur ✅ FAIT (2026-09-20, commit `9108a2c`)** — fiche passée de 90 à 104 lignes : **13 idées clés** (ajoutées : Zuhandenheit/Vorhandenheit, quotidienneté et chute [Verfallen/Gerede/Neugier/Zweideutigkeit], temporalité ekstatique) ; section `## Postérité / Héritage` créée (Gadamer, Ricoeur, Derrida, Lyotard, Foucault, Deleuze ; Lévinas, Merleau-Ponty ; Arendt, Strauss, Löwith ; Lacan, Stiegler ; Bultmann, Beaufret ; Rorty, Vattimo, deep ecology, philosophie du care) ; **citations vérifiées** (SZ §41 S.191-192, SZ §50 S.258, GA 7 S.36, GA 9 S.342). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Nietzsche — creusement en profondeur ✅ FAIT (2026-09-20, commit `b2cbb0f`)** — fiche passée de 91 à 107 lignes : **13 idées clés** (ajoutées : Dionysos/Apollon, Umwertung aller Werte, innocence du devenir, dionysisme/affirmation de la vie, éternel retour comme critère d'affirmation) ; section `## Postérité / Héritage` créée (Jaspers, Heidegger, existentialisme français [Sartre/Camus/Beauvoir], postmodernisme [Deleuze/Foucault/Derrida], psychologie analytique [Jung], appropriations politiques [Elisabeth Förster-Nietzsche, nazisme], littérature et arts, PNS) ; **6 citations vérifiées** (GD Sprüche und Pfeile §8 KSA 6 S.85 ; Z Vorrede §4 et §5 ; FW §341 KSA 3 S.570 ; EH KSA 6 S.258 ; FW §276 pour amor fati). Note *La Volonté de Puissance* clarifiée (compilation, pas une œuvre de Nietzsche). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Augustin d'Hippone — creusement en profondeur ✅ FAIT (2026-09-20, commit `0b8fa43`)** — fiche passée de 100 à 107 lignes : **13 idées clés** (passée de 10 à 13 : ajoutées Trinité comme analogie de l'âme, création ex nihilo/aevum vs tempus, herméneutique littéral/allégorique) ; section `## Postérité / Héritage` enrichie (Ans. + Bonaventure + Ockham, Réforme/Luther/Calvin/jansénisme, philosophie de l'histoire [Bossuet/Vico/Lumières], phénoménologie [Husserl/Heidegger/Merleau-Ponty], herméneutique [Gadamer/Ricœur], Taylor/*Sources of the Self*) ; **5 citations sourcées** (Conf. I 1,1 CSEL 33 : *fecisti nos ad te* ; Conf. XI 26,33 CSEL 33 : *distentio animi* ; Sol. II 1,1 CSEL 89 : *si fallor, sum* ; De lib. arb. CCSL 29 : *Nisi credideritis* ; In Io. ev. tract. CCSL 36). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Thomas Hobbes — creusement en profondeur ✅ FAIT (2026-09-20, commit `36cf73d`)** — fiche **refondue** de 64 à 84 lignes : **12 idées clés** (matérialisme mécaniste, état de nature/bellum omnium, contrat mutuel, souveraineté absolue, Léviathan comme personne artificielle, droit/loi naturelle, loi du silence, transfert réciproque, corps politique comme mécanisme, irrationalité de la sédition, refus du dualisme cartésien, critique de la scolastique) ; section `## Postérité / Héritage` créée (libéralisme [Locke/Rousseau], matérialisme français [La Mettrie/d'Holbach], Kelsen, H.L.A. Hart, Carl Schmitt, réalisme en RI [Morgenthau/Aron], théorie du choix rationnel) ; **2 citations sourcées** (Leviathan Part I Ch.XIII : *solitary poor nasty brutish and short* ; *bellum omnium contra omnes*) ; **correction factuelle majeure** : « homo homini lupus » n'est PAS forgé par Hobbes — proverbe de Plaute (*Asinaria* v.495), popularisé par Érasme (*Adagia* I 1,70) ; Hobbes l'utilise dans la dédicace de *De Cive* (« Man to Man is an arrant Wolfe »), pas dans le Léviathan. Liens cassés corrigés (Marx → Karl_Marx, Contrat_Social/Etat_de_Nature → texte annoté). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Husserl — creusement en profondeur ✅ FAIT (2026-09-20, commit `d74231f`)** — fiche **refondue** de 53 à 87 lignes : **12 idées clés** (noèse-noème, réduction transcendantale, epochè, Lebenswelt, intersubjectivité transcendantale, temporalité immanente, antipsychologisme, philosophie comme *Ur Wissenschaft*, idéalisation, Wesensschau) ; section `## Postérité / Héritage` créée (Heidegger/Sartre/Merleau-Ponty/Lévinas/Gadamer/Ricoeur, philosophie de l'esprit) ; **3 citations sourcées** (Hua XIX/1 S.10 « Zu den Sachen selbst » ; Hua 3/177 *Ideas I* ; Hua 3/1 §24) ; **correction critique** : « consciousness is always consciousness of something » = Brentano (*Psychologie vom empirischen Standpunkt*, 1874), pas Husserl ; Husserl l'a systématisé via la structure noèse-noème. Lien Edith Stein → texte annoté. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] John Locke — creusement en profondeur ✅ FAIT (2026-09-20, commit `9873645`)** — fiche passée de 65 à 76 lignes : **12 idées clés** (ajoutées : critique des idées innées, qualités premières/secondes, nominalisme, loi naturelle, séparation des pouvoirs, tolérance religieuse, théorie de la perception, identité personnelle) ; section `## Postérité / Héritage` créée (empirisme → Berkeley → Hume, libéralisme politique → Déclaration d'Indépendance 1776, §§87-88 du *Second Treatise* paraphrasés dans *life, liberty and the pursuit of happiness* ; §§168-171 → doctrine de résistance à la tyrannie ; Marx, chapitre I du *Capital* vs propriété lockienne) ; **2 citations vérifiées** (*Essay* I.1.2 « white paper void of all characters » ; *Second Treatise* §57 « preserve and enlarge freedom » Nidditch p.57). Liens croisés enrichis (Berkeley, Hume, Rousseau, Mill, Rawls). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Søren Kierkegaard — creusement en profondeur ✅ FAIT (2026-09-20, commit `7fb249a`)** — fiche passée de 65 à 81 lignes : **12 idées clés** (stades de l'existence, saut de la foi, vertige de la liberté [SKS 4, 365], subjectivité=vérité [SKS 7, 186-187], paradoxe absolu, individu singulier, communication indirecte, désespoir comme maladie de l'esprit, critique de l'hégélianisme, antipathie sympathisante, attaque du Christendom, foi comme répétition) ; section `## Postérité / Héritage` créée (Heidegger, Sartre, Camus, Arendt, Jaspers, Marcel, Buber, Frankl, Tillich, Barth, Altizer) ; **2 citations sourcées** (*Begrebet Angest*, SKS 4, p. 365 ; *Post-scriptum*, SKS 7, pp. 186-187) ; liens croisés enrichis (Hegel, Nietzsche, Heidegger, Sartre). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Thomas d'Aquin — creusement en profondeur ✅ FAIT (2026-09-20, commit `e0c2b1e`)** — fiche passée de 87 à 98 lignes : **12 idées clés** (ajoutées : distinction essence/existence, participation, causalité instrumentale, libre arbitre, théorie de la connaissance) ; section `## Postérité / Héritage` créée (scolastique espagnole/Vitoria, droit naturel moderne, néothomisme/Gilson/Maritain, pensée sociale de l'Église, philosophie analytique de la religion) ; **5 citations sourcées** (*ST* I, q.1, a.8 ad 2 ; *ST* I, q.76, a.1 ; *ST* I, q.2, a.1 ; *ST* I-II, q.91, a.2 ; « paille » = attribuée, source Tolomeo/Bernard de Pavia) ; **correction attribution majeure** : la citation « la foi et la raison sont deux ailes » = Jean-Paul II *Fides et ratio* (1998), citant Thomas, pas une citation directe de Thomas. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Jean-Jacques Rousseau — creusement en profondeur ✅ FAIT (2026-09-20, commit `e0c1d45`)** — fiche passée de 118 à 103 lignes : **12 idées clés** (ajoutées : perfectibilité, religion civile, critique de la civilisation, souveraineté inaliénable, pédagogie de l'expérience, sentimental existence) ; section `## Postérité / Héritage` créée (Kant, Révolution française, Hegel, Marx, Proudhon, Pestalozzi, Montessori, Arendt, écologie politique) ; **4 citations sourcées** (OC Pléiade : *Contrat social* I.1 p.351 ; *Discours inégalité* p.164 ; *Émile* I p.245 ; *Contrat social* II.3 p.371). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Spinoza — creusement en profondeur ✅ FAIT (2026-09-20, commit `e0c1d45`)** — fiche passée de 99 à 83 lignes : **12 idées clés** (ajoutées : parallélisme, éternité de l'âme, superstition/peur, démocratie naturelle, amor Dei intellectualis, trois genres de connaissance) ; section `## Postérité / Héritage` créée (Hegel, Nietzsche, Deleuze, Negri/Hardt, Latour, Einstein) ; **3 citations sourcées** (*Éthique* I déf.6 Deus sive Natura ; *Éthique* V prop.42 Beatitudo ; *Traité politique* VIII) ; **correction attribution majeure** : « la liberté est la conscience de la nécessité » = Hegel (*Encyclopédie* §158) + Engels (*Anti-Dühring*), pas Spinoza ; Spinoza décrit l'illusion du libre arbitre (*Lettre à Schuller* 58, 1674). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Socrate — creusement en profondeur ✅ FAIT (2026-09-22, commit `b06a51c`)** — fiche passée de 100 à 142 lignes : **13 idées clés** (elenchos *Mém.* IV,7,1 ; ironie *Ap.* 21d ; maïeutique *Théét.* 149a ; ignorance socratique — « je sais que je ne sais rien » marquée **reconstituée**, attesté 21d + DL II 32 ; vertu=connaissance ; daimonion 31c-40a ; examen de vie **38a** ; procès 399 ; exemplarité Criton/Phédon ; le taon **30e** ; eudaimonia ; ne jamais mal faire **Criton 49b-49d** ; philosophie face à la mort) ; section `## Postérité / Héritage` créée ; **7 citations sourcées** ( Stephanus vérifiés Perseus ; « connais-toi toi-même » = attribué, inscription delphique) ; retours bidirectionnels posés (Épistémologie, Cynisme, Stoïcisme — compte 44 → **41**) ; nouvelles relations typées (Diogène, Aristote, Zénon, Kierkegaard, Érasme, Montaigne, Camus, Nietzsche). Non vérifié (pied de fiche) : Stephanus exact de « connais-toi toi-même », datation *Mémorables*, naissance 470 vs 469. `verify_links.py` : 0 lien cassé.
- **[P3] Foucault — creusement en profondeur ✅ FAIT (2026-09-22, commit `9b437dd`)** — fiche passée de 59 à 107 lignes : **13 idées clés référencées** (épistémè/archéologie, fin de l'homme [Mots et les choses p. 398], pouvoir/savoir, dispositif, biopouvoir, gouvernementalité, panoptisme, technologies de soi, confession, construction historique de la sexualité, critique de l'universalisme, expérience-limite, fonction-auteur) ; table Œuvres 8 lignes (aucune fiche-œuvre dans `D_Oeuvres/`, vérifié `ls`) ; section `## Postérité / Héritage` ; **3 citations sourcées** ( Gallimard 1966 p. 398 ; HS t. 1 1976 p. 125-126 ; Surveiller et punir p. 53 — pagination signalée) ; 3 candidats de citation écartés faute de source ; liens ajoutés (Nietzsche, Sartre, Kant, Heidegger, Marx, Arendt, Butler, Hardt & Negri, Habermas, Stiegler ; Deleuze/Agamben/Canguilhem non fichés → texte). `verify_links.py` : 0 lien cassé.
- **[P3] Saint_Simon — creusement en profondeur ✅ FAIT (2026-09-22, commit `b68d34c`)** — fiche passée de 60 à 106 lignes : identité **Henri 1760-1825** clarifiée (géologue 1675-1755 écarté explicitement) ; **correction** : le triptyque théologique → métaphysique → positif était de **Comte**, pas Saint-Simon ; **correction** : tentative de suicide = **9 mars 1823** (pas 1813-14) ; tome III *L'Industrie* (1817) = de Comte ; **13 idées clés** (industrialisme, administration des choses, politique comme science positive, morale laïque, Nouveau christianisme, deux systèmes féodal/industriel…) ; **7 citations** : 2 attestées Wikisource *Nouveau christianisme*, 5 marquées attribuées (« administration des choses » locus débattu, popularisée par Engels *Anti-Dühring*) ; 2 candidats écartés (introuvables en source primaire). `verify_links.py` : 0 lien cassé.
- **[P3] Montesquieu — creusement en profondeur ✅ FAIT (2026-09-22, commit `6c82123`)** — fiche passée de 91 à 126 lignes : **13 idées clés** (séparation pouvoirs ESL XI-6 nuancée « codification postérieure », climats, modération/intermédiaires, liberté = sécurité sous les lois, république/monarchie/déspotisme, commerce et douceur…) ; `## Postérité / Héritage` ajoutée ; **9 citations attestées** (ESL XI-4, XI-6, XI-3, II-2, XV-5, XX-1 vérifiées Wikisource Nourse 1772 ; *Lettres persanes* 80 et 95 ; *Pensées diverses*), **3 retirées** non retrouvées (« clémence vertu d'un roi », « esprit du législateur », V-7) ; **corrections** : vente de charge 1718 → **1726**, citation XV-5 « pays du sucre » remplacée par le texte exact, XI-6 troncature réparée (forme complète attestée). `verify_links.py` : 0 lien cassé.
- **[P3] Pascal — creusement en profondeur ✅ FAIT (2026-09-22, commit `a547e68`)** — fiche passée de 94 à 122 lignes : **13 idées clés** avec **clé d'édition Laf./Br./Sel.** (pari, divertissement, cœur, trois ordres, géométrie/finesse, probabilités lettre à Fermat 29/07/1654, jansénisme, critique de Descartes…) ; `## Postérité / Héritage` ajoutée (histoire éditoriale, Kierkegaard, Camus, Nietzsche, théorie des jeux) ; **12 citations attestées**, 1 retirée (« L'imaginaire se plaît… ») ; **corrections** : *Traité du triangle* écrit 1654 **publié posth. 1665**, cote « fait pour penser » → **Br. 146**, attribution Nietzsche → lettre à Brandes 20/11/1888 (+ *Aurore* §199). `verify_links.py` : 0 lien cassé.
- **[P3] Diderot — creusement en profondeur ✅ FAIT (2026-09-22, commit `fa3d468`)** — fiche passée de 83 à 158 lignes : biographie développée (Vincennes 1749, Encyclopédie, Catherine II, mort 1784) ; table Œuvres complétée ; **13 idées clés** (matérialisme moniste *Lettre sur les aveugles*, sensibilité de l'âme, organicisme, théâtre bourgeois, Encyclopédie comme raison vivante, critique finalisme, condition féminine…) ; `## Postérité / Héritage` ; **15 citations sourcées** ; **17 liens penseurs** (cibles vérifiées — Montesquieu, Rousseau, Voltaire, Helvétius, Condillac, D'Alembert, Taine, Engels…). `verify_links.py` : 0 lien cassé.
- **[P3] Schopenhauer — creusement ✅ FAIT (2026-09-22, `682c78a`)** — 91→131 lignes : 13 idées clés (volonté §18-21, pr. individuation **livre II §23** [corrigé], pendule §57, dénégation §71…) ; 11 citations : **10 attestées** (zeno.org éd. Grisebach), 2 attribué, aphorisme 184 **écarté introuvable** ; correction **Francfort 1833-1860**. 0 lien cassé.
- **[P3] Friedrich_Engels — creusement ✅ FAIT (2026-09-22, `9e0acfa`)** — 98→118 lignes : 13 idées clés sourcées, Œuvres 7→13 lignes ; 10 citations (9 attestées) ; **« opium du peuple » et « conditions trouvées » NON attribuées à Engels** (= Marx) ; citation « liberté des femmes » non retrouvée → retirée ; dates *Idéologie allemande* / *Dialectique de la nature* corrigées. 0 lien cassé.
- **[P3] Petrarque — creusement ✅ FAIT (2026-09-22, `f63840e`)** — 86→122 lignes : 13 idées clés sourcées, 12 œuvres datées, Postérité ; **8 citations attestées** (RS 61/85/134/366, Fam. IV,1) ; corrections : Grand Schisme 1378 = **posthume** (mort 1374), *De vita solitaria* **1346**, *De otio religioso* **1347**, « moine augustinien » retiré (ordres mineurs), Ventoux = lettre à **Dionisio da Borgo San Sepolcro** 26/04/1336 ; 3 citations fausses retirées (dont attribution « géants/nains »). 0 lien cassé.
- **[P3] Camus — creusement ✅ FAIT (2026-09-22, `11ad7b2`)** — 91→132 lignes : 13 idées clés sourcées, 18 œuvres, Postérité ; **13 citations attestées** (contrôlées en ligne), 5 formules propagées écartées ; corrections : décès **Villeblevin (Yonne)**, Combat fin 1940-1944, PCF 1935-1937, thèse DES mai 1936, citation « rayons et d'étoiles » relocalisée *Mythe* ch. I. 0 lien cassé.
- **[P3] Thomas_More — creusement ✅ FAIT (2026-09-22, `7084993`)** — 94→130 lignes : 13 idées clés, 11 œuvres, Postérité ; **8 citations attestées** (*Utopia* I/II Gutenberg, procès *EW*) + 3 rapportées ; corrections : béatification **1886** / canonisation **1935**, **4 enfants sans « Henry »**, « Mythrendus » retiré (introuvable), pas de bûcher d'hérétiques dans *Utopia* II (vérifié texte), citations « mourir roi d'Angleterre » / « je refuse Dieu même » écartées (non attestées). 0 lien cassé.

### 🔍 Dette de revue — lot `eb67414` (7 fiches creusées le 23-09, committées à froid le 27-09)

> Protocole [`VERIFICATION.md`](./VERIFICATION.md) : **une fiche à la fois**, contrôle sur source
> primaire, statut explicite de chaque citation (attesté / attribué / non vérifié), pied
> `Fact-check`, `verify_links.py` + `--bidirectional` (les retours manquants ne doivent **jamais**
> augmenter), commit seul. Ordre d'attaque : le plus fragile d'abord.

| # | Fiche | Lignes | Citations | Statut |
|---|---|---|---|---|
| 1 | `Plotin` | 132→141 | 7 retrouvées mot à mot sous Bouillet | ✅ `b1e8ee0` (2026-09-28) |
| 2 | `Giordano_Bruno` | 124→131 | 8 (4 collationnées / 4 SEP) | ✅ `a028c78` (2026-09-28) |
| 3 | `Fichte` | 124 | à contrôler | ⬜ |
| 4 | `Galilee` | 120 | 4 | ⬜ |
| 5 | `Feuerbach` | 118 | à contrôler | ⬜ |
| 6 | `Taine` | 117 | à contrôler | ⬜ |
| 7 | `Machiavel` | 110 | **12** citations à contrôler (`## Postérité` existe déjà, l. 48) | ⬜ |

**Réserve sur le filtre « déjà creusé ? »** (`## Postérité` + ≥ 12 idées) — **rectifié le 2026-09-28** :
le filtre ne trompe que dans un sens. **Faux négatif : aucun** — `Machiavel` a bien `## Postérité /
Héritage` (l. 48) et **13** idées numérotées (la mention contraire de cette ligne, d'`AGENTS.md` et de
`PLAN.md` était une affirmation jamais remesurée) ; **faux positifs** côté `Descartes` (99 l., 12 idées),
`Leibniz` (130 l., 13), `Spinoza` (83 l., 12) et `Kant` (94 l., 12) : section présente mais fiche
compactée, donc déjà ✅. Ne pas s'en contenter sans `git log -1 --format=%s -- C_Philosophes/<fiche>.md`.

**Angle mort de la file** : `rank_philosophes.py --max-lines 100` révèle **16** fiches courtes non
creusées, pas 8. Les 8 absentes de `PLAN.md` : `Diogene_de_Sinope` 61, `Rawls` 62, `Herbert_Spencer`
63, `Tocqueville` 87, `Brentano` 96, `Proudhon` 96, `Pic_de_la_Mirandole` 97, `Zenon_de_Kition` 100.

### ▶ Reprise — prochaine session (détail complet : [`AGENTS.md`](./AGENTS.md), section « ▶ Reprise »)

1. **Finir la dette de revue** (chantier A) — une fiche = un commit, puis un commit docs :
   `Fichte` (n°3) → `Galilee` (n°4, 4 citations) → `Feuerbach` (n°5) → `Taine` (n°6) →
   `Machiavel` (n°7, **12** citations — ⚠️ la section `## Postérité / Héritage` **existe déjà**,
   l. 48 : il n'y a rien à « ajouter », seulement vérifier).
2. **Méthode imposée** : corpus téléchargé en local puis `grep` (jamais de lecture pleine page en
   contexte) ; `source_check` pour localiser, `fetch_content` pour prouver ; statut explicite de
   chaque citation (attesté / reproduit par une source secondaire / non vérifié) ; pied
   `Fact-check` daté sans effacer le précédent ; `verify_links.py` **0 cassé** et
   `--bidirectional` **jamais > 39** avant chaque commit. Protocole détaillé :
   [`VERIFICATION.md`](./VERIFICATION.md). ⚠️ **Rectifié le 28-09** : seule `zeno.org` est
   réellement injoignable (curl exit 28, 0 octet) ; **`de.wikisource.org` est accessible** (200 sur
   `Hauptseite` et sur l'API) — le claim contraire venait d'un path d'API erroné (`/api.php` au lieu
   de `/w/api.php`) et de pages-racines qui ne contiennent que le menu. Le texte est dans les
   **sous-pages** (`list=allpages&apprefix=<Titre>/`).
3. **Pièges à rechercher activement** : attribution composite (deux
   passages fondus), référence héritée jamais recoupée, collation annoncée mais non faite,
   traduction qui déplace le sujet ou change le nombre, page d'une édition non ouverte, œuvre et
   volume confondus, **consigne de doc jamais remesurée** (le 28-09 : « ajouter la `## Postérité`
   absente de `Machiavel` » et « `de.wikisource` inaccessible » étaient tous deux faux sur disque),
   compteur de doc faux (remesurer sur disque).
4. **Angles morts assumés** : pagination Aquilecchia (BOI/BOL) des citations de Bruno ; italien du
   *Spaccio* ; latin du *De triplici minimo* et de la *Summa terminorum* ; « 9 juin 1889 » et phrase
   de Spampanato ; **39 retours bidirectionnels manquants** (cleanup séparé) ; corpus jetable
   `/tmp/bouillet`, `/tmp/bruno`.
5. **Ne reprendre les creusements qu'après la dette de revue**, et **remesurer la file** avant :
   16 fiches courtes sans `## Postérité`, dont 8 hors `PLAN.md` (`Diogene_de_Sinope` 61, `Rawls` 62,
   `Herbert_Spencer` 63, `Tocqueville` 87, `Brentano` 96, `Proudhon` 96, `Pic_de_la_Mirandole` 97,
   `Zenon_de_Kition` 100).
6. **Outillage `~/.pi/agent/`** : `summaryModel` = `minimax/MiniMax-M2.7:low` (sauvegarde
   `.bak-20260928`) ; `npm:@ollama/pi-web-search` **désinstallé** (ne pas le remettre) ; tester
   tout changement de modèle avec `workflow: "auto-summary"` + `numResults: 1`.

### 🔁 Batch 2026-09-27 — 4 workers en parallèle (branche `feat/auto-20260927-8c0c2d44`)

> Protocole : 4 workers, **aucun commit** (l'orchestrateur commite pour éviter les conflits d'index
> git sur une branche partagée), chacun strictement limité à sa fiche. Les plans d'idées clés
> fournis aux workers contenant des fragments corrompus, une **consigne de reprise** leur a été
> envoyée en cours de route : rien de ces plans n'est retenu sans confirmation en ligne.

- **[P3] Marsile_Ficin — creusement ✅ FAIT (2026-09-27, `4007263`)** — 95→124 lignes : 13 idées clés, 12 œuvres, Postérité ; **11 citations sourcées livre/chapitre** (*De amore* I,4 / II,6 / II,9 / VI,2 / VI,3 / VII,13 ; *Theologica Platonica* 1.1 et 14.7 ; *De christiana religione* I,1 ; *De vita* III.8 ; lettre à Côme de Médicis, sept. 1462). Sources : SEP « Marsilio Ficino » 2024, Kristeller 1967, éd. anglaise intégrale du *De amore*. Corrections : titre exact *Theologica Platonica de Immortalitate Animarum* ; 1469-1474 / imprimée 1482 ; *De triplici vita* → *De vita libri tres* ; 4 citations non localisables retirées ; Léonard de Vinci inversé (il **critique** les platoniciens) ; « Académie » mise entre guillemets (SEP refuse d'y voir une école) ; 5 œuvres non attestées par les sources consultées écartées (mentionnées en Fact-check).
- **[P3] Habermas — creusement ✅ FAIT (2026-09-27, `e043580`)** — 60→124 lignes : 13 idées clés, 22 œuvres, Postérité ; **9 citations sourcées**. Sources : SEP, IEP, Wikipédia DE/FR, nécrologies FAZ/taz, **Suhrkamp**. Corrections majeures : **décès 14 mars 2026 à Starnberg, 96 ans** (l'ancienne fiche portait « 17 avril 2024, Bonn ») ; naissance **18 juin** 1929 (pas 18 juillet) ; thèse réelle = *Das Absolute und die Geschichte* (Bonn, févr. 1954, sur Schelling) — la « Einleitung zur neuen Philosophie » et l'arrestation par la Gestapo n'existent pas ; assistant d'Adorno **1956-1959** ; en 1964 il **refuse** la direction de l'Institut ; 3 titres d'œuvres rectifiés ; 3 citations non localisables supprimées.
- **[P3] Merleau-Ponty — creusement ✅ FAIT (2026-09-27, `0b05457`)** — 60→134 lignes : 13 idées clés, 12 œuvres, Postérité ; **11 citations attestées** avec pagination « Tel » (PP 1976, V&I 1988). Sources : SEP « Merleau-Ponty », Wikipédia FR, catalogue BnF. Corrections : naissance **14 mars 1908, Rochefort-sur-Mer** (l'ébauche disait « Nantes ») ; décès **3 mai 1961** (pas 1960) ; « Sens et Propos 1960 » **inexistant** → *Sens et non-sens* 1948 ; *La Prose du monde* 1969 (posthume) ; *Le Visible et l'invisible* — texte établi par **Claude Lefort** (et non « sous les soins d'Alphonso De Waelhens ») ; thèses soutenues **juillet 1945** ; « charnière de l'être » non attestée (terminologie réelle : *entrelacs* / *chiasme*) ; « Captivité 1940-1945 » et « école de Boulogne » écartés.
- **[P3] George_Berkeley — creusement ✅ FAIT (2026-09-27, `8169d4c`)** — 61→125 lignes : 13 idées clés, 16 œuvres, Postérité ; **9 citations attestées et localisées**. Sources : SEP (rév. 12/08/2026), Britannica, MacTutor, EB1911, Project Gutenberg (PG 4722/4723/4724), Eighteenth-Century Poetry Archive. Corrections : évêché de **Cloyne** (janv. 1734, consacré 19 mai 1734) — aucun évêché d'Auckland dans les sources ; naissance **12 mars 1685, château de Dysart** (pas « Irishtown ») ; décès **14 janvier 1753** ; 3 citations non localisables supprimées ; « esse is percipi » est un **latin hybride** de Berkeley (la forme latine pure est une attribution tardive fautive) ; arbitrage de numérotation documenté (Introduction §§ 1-25 puis corps §§ 1-156 — « Introduction § 3 » ≠ « I § 3 » ; les *Dialogues* n'ont **aucune** numérotation de sections). **Loci recontrôlés par l'orchestrateur sur le texte Gutenberg** : table et « ESSE is PERCIPI » en I § 3, « raised a dust » en Introduction § 3, argument du maître en § 23.

> **Bilan du batch** : 4 fiches, **507 lignes** au total, 40 citations toutes attestées, 12 citations non localisables retirées, 9 corrections factuelles majeures, 1 lien cassé réparé (`B_Disciplines/Philosophie_de_lEsprit` sans nom de fichier, détecté par deux workers), 3 corrections de l'orchestrateur (qualification du lien Bacon→Berkeley, attribution de la priorité du juste à Rawls, mot parasite « lopathique » → « l'accès pathique à autrui »). Retours bidirectionnels : **39, inchangés** (les workers lient penseur→hub, pas hub→penseur, par construction du script).

### 🔁 Chantier ouvert — « un philosophe à la fois » (protocole 2026-09-19)

> **Principe** : une fiche à la fois, en commençant par les penseurs **les plus centraux et les plus
> courts**. Un creusement = une fiche + sa vérification + son commit.
> **Mesure** : `python3 scripts/rank_philosophes.py --max-lines 100` (centralité = fiches citantes,
> **toutes formes de liens** — ne compter que les liens wiki-racine sous-estime : Kant 28 au lieu de 40).
> **Protocole complet** : [`PLAN.md`](./PLAN.md) · **fact-check et recherche en ligne** :
> [`VERIFICATION.md`](./VERIFICATION.md) · **reprise par un agent** : [`AGENTS.md`](./AGENTS.md).

| # | Fiche | Renvois | Lignes | Statut |
|---|---|---|---|---|
| 1 | `Kant` | 40 | 94 | ✅ `a8f2e26` |
| 2 | `Aristote` | 40 | 141 | ✅ `0824f58` |
| 3 | `Descartes` | 39 | 106 | ⬜ |
| 4 | `Platon` | 35 | 126 | ✅ creusé (109→126) |
| 5 | `Hegel` | 32 | 120 | ✅ `2e8b095` |
| 6 | `Hume` | 30 | 105 | ✅ `48fb191` |
| 7 | `Karl_Marx` | 29 | 114 | ✅ `2383b5a` |
| 8 | `Heidegger` | 25 | 104 | ✅ `9108a2c` |
| 9 | `Nietzsche` | 25 | 107 | ✅ `b2cbb0f` |
| 10 | `Thomas_Hobbes` | 18 | 84 | ✅ `36cf73d` |
| 11 | `Augustin_d_Hippone` | 21 | 107 | ✅ `0b8fa43` |
| 12 | `Husserl` | 15 | 87 | ✅ `d74231f` |
| 13 | `John_Locke` | 13 | 76 | ✅ `9873645` |
| 14 | `Soren_Kierkegaard` | 13 | 81 | ✅ `7fb249a` |
| 15 | `Thomas_d_Aquin` | 18 | 98 | ✅ `e0c2b1e` |
| 16 | `Jean_Jacques_Rousseau` | 21 | 103 | ✅ `e0c1d45` |
| 17 | `Spinoza` | 20 | 83 | ✅ `e0c1d45` |
| 18 | `Socrate` | 19 | 142 | ✅ `b06a51c` (2026-09-22) |
| 19 | `Foucault` | 9 | 107 | ✅ `9b437dd` (2026-09-22) |
| 20 | `Saint_Simon` | 9 | 106 | ✅ `b68d34c` (2026-09-22) |
| 21 | `Montesquieu` | 10 | 126 | ✅ `6c82123` (2026-09-22) |
| 22 | `Pascal` | 10 | 122 | ✅ `a547e68` (2026-09-22) |
| 23 | `Diderot` | 9 | 158 | ✅ `fa3d468` (2026-09-22) |
| 24 | `Schopenhauer` | 9 | 131 | ✅ `682c78a` (2026-09-22) |
| 25 | `Friedrich_Engels` | 9 | 118 | ✅ `9e0acfa` (2026-09-22) |
| 26 | `Petrarque` | 8 | 122 | ✅ `f63840e` (2026-09-22) |
| 27 | `Camus` | 8 | 132 | ✅ `11ad7b2` (2026-09-22) |
| 28 | `Thomas_More` | 8 | 130 | ✅ `7084993` (2026-09-22) |
| 29 | `Marsile_Ficin` | 8 | 124 | ✅ `4007263` (2026-09-27) |
| 30 | `Habermas` | 7 | 124 | ✅ `e043580` (2026-09-27) |
| 31 | `Merleau-Ponty` | 7 | 134 | ✅ `0b05457` (2026-09-27) |
| 32 | `George_Berkeley` | 7 | 125 | ✅ `8169d4c` (2026-09-27) |

**[Audit factuel] Aristote — Bekker + Hegel ✅ FAIT (2026-09-22, skill `philo-verify`)** : les 8 numéros
Bekker restants et la phrase Hegel ont été contrôlés en ligne — **9/9 confirmés, 0 correction** :
`Politique` I 1253a (texte primaire Perseus : « man is by nature a political animal » en 1253a) ;
`Métaphysique` I 982b (982b12-13, wonder formula) ; `Métaphysique` Γ 1003a (Γ.2 « many senses in which
a thing may be said to be », text Ross/Internet Classics) ; `De l'âme` III 431b (431b20-24, « soul is
in a way all beings », 2 sources académiques) ; `Éthique Nic.` II 1106b (définition de la vertu comme
moyenne, Perseus + Wikisource Ross) ; `Éthique Nic.` I 1098a (définition du bonheur, EN I.7 = 1098a16-18) ;
`Éthique Nic.` IX 1166a (« another self », Perseus) ; `Éthique Nic.` I 1096a (1096a11-15, « both are dear
… prefer the truth » — la note de la fiche sur le statut de paraphrase est déjà correcte) ; Hegel
« substance devenue sujet » = PhG Vorrede §17-18/§20 (déjà vérifié au creusement Hegel `2e8b095`).
Le trou de vérification d'Aristote est **clos**.

> Vérifier avant chaque commit : `python3 scripts/verify_links.py` (doit afficher « LIENS CASSÉS : AUCUN »).

---

## 📏 Métrique de fin de projet

- Zéro dossier vide (hors `notes/` · `textes/` · `commentaires/`) — ✅ **atteint** : tous les sous-dossiers « courants » sont remplis → Phase 6 terminée (**11/11 faits** : Patristique, Rationalisme, Scolastique, Humanisme, Philosophie_Politique, Empirisme, Lumieres, Existentialisme, Phenomenologie, Philosophie_Analytique, Science)
- Toute fiche ≥ 2 liens sortants — ✅ **atteint** (96/96 au 2026-09-15, Phase 1+7)
- Bidirectionnalité — ✅ pour les hubs (concepts, disciplines, périodes) ; asymétrie assumée entre penseurs (cf. Phase 1)
- `D_Oeuvres/` ≥ 6 œuvre fondatrices — ✅ **atteint** (14 œuvres, Phase 3+7)
- `wiki/` réintégré ou archivé avec décision tracée — ✅ réintégré (Phase 5)
- 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms — ✅ **atteint** (Phase 7 vérif.)

## 🧭 Conventions (rappel)

- **Fiches** : modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) — les quatre types de relations entre penseurs (Filiation · Influence · Opposition · Continuité) y sont documentés.
- **Dossiers** : camelCase / `_`, **pas d'accents**, ordre alphabétique (sauf README).
- **Chaque fiche créée** : liens bidirectionnels dès la création (pas de fiches isolées).
- Ce `TODO.md` est mis à jour à chaque coche + ligne « Dernière mise à jour » en tête.
