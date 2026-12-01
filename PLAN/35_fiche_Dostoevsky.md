# 35. SESSION 2026-11-30 — création de la fiche Dostoïevski

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commit de contenu : **`4f518af`**.

**Ce qui a été fait.** La fiche manquante, attendue par trois fiches existantes qui la mentionnent en texte seul : `C_Philosophes/Fedor_Dostoevsky.md` (**119 l.**), 144ᵉ penseur de `C_Philosophes/`.

- **Biographie** (vérifiées en ligne — Wikipedia, Britannica, Wikisource fr) : 1821-1881, Moscou → Saint-Pétersbourg ; fil d'ingénierie (Nikolayev), démission 1846, arrestation pour le cercle Petrashevsky (1849), condamnation à mort commuée (16 novembre 1849), quatre ans de travaux forcés en Sibérie (stockade d'Omsk, relâché en février 1854), retour en 1856 ; mariages Maria Dmitrievna Isaeva (1857-1864) et Anna Grigoriévna Snitkina (1867), quatre enfants dont Lyubov.
- **Œuvres majeures** : 16 lignes, dont *Le Double* (1846), *Souvenirs de la maison de la mort* (1860-1862), *Notes de sous-sol* (1864), *Crime et Châtiment* (1866), *Les Démons* (1871-1872), *Les Frères Karamazov* (1879-1880).
- **Idées clés** : 10 (l'homme de sous-sol, l'immortalité comme fondement de la moralité, la théodicée des enfants, le Grand Inquisiteur, la culpabilité, le dédoublement, la pitié impossible, le nihilisme comme théologie du vide, la liberté comme fardeau, la critique de la modernité) + développement structuré.
- **5 citations collationnées** sur la traduction française de Mongault (1904-1905 ; 1923 ; NRF 1935) : *La Révolte* et *Le Grand Inquisiteur* (Livre V, ch. 4-5) — la théodicée, le billet de Sartre, la pitié du Christ, la liberté repoussant le miracle et l'autorité.
- **Maillage** : §X de `05_XIXe_Siecle/periode.md` (ligne Dostoïevski + checklist `[x]`) ; Sartre (2 passages + footer), Camus, Vladimir_Soloviev — tous les passages « Dostoïevski » retournés en liens.
- **Concepts reliés** : Angoisse, Angoisse existentielle, Libre arbitre, Liberté, Nihilisme, Authenticité, Mort, Conscience. **Disciplines** : Littérature + Éthique. **Hubs** : XIXe siècle.

## 35.1 — La formule « si Dieu n'existe pas, tout est permis » est une contraction

La formule est partout dans l'index des fiches : Sartre la cite dans *L'Existentialisme est un humanisme* (1946, p. 26). Mais le passage original est **plus long** — il n'est pas « tout est permis » : il décrit la guerre des hommes contre l'immortalité, la loi morale qui n'existe plus sans transcendance (Mioussov rapporte les paroles d'Ivan ; les termes « anthropophage » et « immortalité » sont les éléments centraux, pas Dieu seul).

Le vault portait « Dostoïevski → Sartre : reformulation » — c'est correct. La fiche de Dostoïevski ajoute ce que le vault n'avait pas écrit : la **contraction**, et l'échec à porter un slogan sur la foi. La précision importée : Sartre n'a pas cité un passage plus court — il a **tronqué** un passage pour faire un slogan. C'est consigné au pied de fiche.

## 35.2 — Citations et vérification

Les cinq citations sont **collationnées mot à mot** sur la traduction Mongault (Wikisource fr, Livre V), chapitre 4 (*La Révolte*) et chapitre 5 (*Le Grand Inquisiteur*). **Non collationnés** : aucun texte russe (le vault n'a pas de fiche inter-langue) ; le Livre II (où le passage sur l'anthropophagie se trouve) n'est pas **paginé** ici parce que la source extérieure ne permet pas de lire chaque chapitre avec confiance dans la pagination — le passage y est donc noté comme non paginé.

## 35.3 — Ce qui reste ouvert

- Le Livre II (où vit le passage sur Mioussov, l'immortalité et l'anthropophagie) — pas collationné ; le vault n'a pas de fiche de livre.
- La biographie des deux premières femmes (et des enfants) — non collationnée ; la fiche porte uniquement le minimum vérifié.
- Les lectures postérieures (Freud, Lacan) — données comme « restent à documenter » dans la fiche.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE (7/7)** ; `verify_links` **0 cassé / 0 fuite / 0 retour manquant / casse exacte** ; `citation_check` **0 erreur / 0 avertissement** ; `depth_metrics` **0 sous seuil** ; `INDEX.md` régénéré à **705 l.** (144ᵉ penseur) ; couverture œuvre ↔ penseur **97/169 (57 %)**, sans œuvre liée **72** (dont Dostoïevsky).

**Commit** : `4f518af` (contenu). Docs : **même session, commit docs séparé**.
