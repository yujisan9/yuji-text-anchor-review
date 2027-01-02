# Text Anchor Review — Une bibliothèque légère de correspondance exacte qui complète la recherche approximative

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Version MIT 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [Site officiel](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**Compléter la recherche approximative. Vérifier avec exactitude. Mettre en attente en cas d'incertitude.**

Trouvez largement les candidats avec vos outils de recherche ou d'IA habituels. Avant leur confirmation et leur enregistrement, vérifiez le texte littéral et la position dans la source conservée, même après révision du document. Laissez les candidats incertains non confirmés plutôt que de deviner ou de les écarter.

Text Anchor Review est une bibliothèque Python légère pour cette vérification finale. À partir des instantanés original et cible ainsi que d'un enregistrement d'émission fiable conservé indépendamment, elle vérifie le texte littéral, la position, l'unicité et la cohérence des enregistrements selon son contrat défini.

- **Conserver la souplesse de la recherche :** RapidFuzz, `difflib` de Python, l'extraction IA (LangExtract, par exemple) ou le RAG trouvent des candidats. Cette bibliothèque les complète sans les remplacer.
- **Confirmer ou mettre en attente (HOLD) :** confirmer une position locale uniquement lorsque les conditions exactes sont remplies. Les candidats ambigus, modifiés ou non vérifiés restent en attente. HOLD ne juge pas la véracité de l'information.
- **Faible empreinte :** wheel MIT alpha de 11 398 octets, aucune dépendance externe à l'exécution, aucun service IA externe ni clé API. (0.1.0a4)

Les modèles mathématiques et la vérification formelle conditionnelle étayent certaines règles de confirmation et propriétés de terminaison des algorithmes internes. Ce n'est pas une preuve complète, vérifiée par machine, de l'implémentation Python. Consultez le contrat et les limites ci-dessous pour décider si le produit convient à votre usage. Les outils cités sont des exemples, sans prétention d'intégration officielle ou de recommandation. La démarche préconisée préserve l'étendue de la recherche et applique les contrôles stricts là où ils sont nécessaires ; elle n'exclut pas les contrôles exacts en amont. La bibliothèque ne vérifie ni la vérité sémantique ni l'authenticité des sources.

## Différer en cas d’ambiguïté et déléguer la décision

HOLD est un résultat normal de vérification, pas un échec. Ne pas confirmer une affirmation non résolue ; transmettre le motif du report et les preuves disponibles. Une personne, une IA ou un autre système peut décider ou obtenir des informations supplémentaires et revérifier. L’application appelante pilote ce processus ; ni exécution automatique ni réponse correcte ne sont garanties. Une limite de ressources peut empêcher tout résultat partiel.

Sans position exacte confirmée, conserver l’état retourné, sans inventer de décalage. Une divergence, une incertitude ou une limite ne détermine pas la vérité.

## Points forts et limites

| Point fort | Limite ou hors périmètre |
| --- | --- |
| Égalité littérale caractère par caractère | Recherche floue, variantes orthographiques, reformulations |
| Positions locales exactes des caractères | Compréhension sémantique |
| Relocalisation conditionnelle dans des instantanés révisés | Suivi d'une ancre dont le contexte exact original a changé |
| Comptage intégral des occurrences chevauchantes | Deviner le candidat visé parmi des candidats ambigus |
| Comparaison des identifiants de source, empreinte de l'instantané et enregistrement fiable | Authentifier une source, prouver une affirmation ou établir la vérité |

## Fonctionnement par étapes

1. **Découverte :** recherche approximative, extraction IA ou RAG, avec priorité à l'étendue et à la souplesse.
2. **Après la découverte :** l'appelant vérifie la sélection voulue dans le texte original, conserve indépendamment un enregistrement d'émission fiable.
3. **Vérification finale :** avant confirmation et enregistrement, comparer l'enregistrement soumis et l'instantané cible selon le contrat exact.
4. **Confirmer ou HOLD :** confirmer les positions locales admissibles ; laisser non confirmés les candidats ambigus, modifiés, inconnus ou hors budget, pour jugement ultérieur.

## Usages

- Deep research et RAG : vérifier les positions locales de citations dans le texte conservé.
- Gestion des citations et sources : comparer les identifiants et empreintes locales des instantanés.
- Révision documentaire et audit de données : relocaliser un contexte inchangé et unique, ou le laisser en attente.

Ce n'est ni un moteur de recherche floue, ni un modèle de similitude sémantique, ni un outil de vérification des faits, ni un service d'authentification des sources, ni un moteur universel et rapide de recherche de sous-chaînes. La bibliothèque standard de Python peut suffire pour un document simple.

## Installation

Python 3.12 ou 3.13 requis. 0.1.0a4 est une préversion alpha MIT ; aucun changement du comportement à l'exécution depuis 0.1.0a3. Utilisez le wheel ou l'archive source fournis dans un environnement isolé. Nom de distribution : `yuji-text-anchor-review` ; import : `text_anchor_review`. Téléchargez le wheel ou les sources complètes depuis la [version 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4). 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## Exemple : découverte large, confirmation stricte

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

Sortie attendue :

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

L'appelant doit s'assurer que l'identité de la source, le texte brut extrait et l'enregistrement d'émission fiable sont appropriés et dignes de confiance de manière indépendante. Ne jamais construire l'enregistrement fiable à partir du candidat soumis. La bibliothèque ne récupère pas d'URL, n'authentifie pas les auteurs et ne fournit pas de magasin de confiance.

## Contrat et limites

`Source` identifie l'URL ou l'identifiant demandé, l'URL ou l'identifiant réel, et le périmètre d'extraction. `Snapshot` contient du texte brut non vide, immuable, et son SHA-256 local. `Session.issue(lo, hi, pad=32)` émet un enregistrement de preuve versionné. Les intervalles sont semi-ouverts en indices de chaîne Python (points de code Unicode, pas des octets ou graphèmes).

Utilisez `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)` pour la comparaison indépendante et les limites de ressources. `locate(proof)` vérifie une preuve locale canonique, mais pas que la plage/pad corresponde à la sélection émise indépendamment, ni ces limites.

Le corps inchangé provenant de la même source conserve la sélection originale. Sinon le contexte exact d'origine doit être unique dans les deux instantanés et le terme sélectionné identique. Pas de normalisation, réparation des espaces ou correspondance floue.

| Résultat | Signification |
| --- | --- |
| SAME_BODY | Même corps original et sélection |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | Contexte exact unique ; position locale confirmée |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | Contexte insuffisant ou ambigu |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | Contexte exact d'origine introuvable |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | Identité de source ou cible non vérifiée |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | Enregistrement indépendant incompatible ou limites dépassées |

Les types/plages hors contrat peuvent produire des exceptions. Les limites de caractères ne constituent pas une limite générale de temps CPU/RSS et ne couvrent ni l'acquisition préalable ni la création des instantanés. Exceptions, états non confirmants et entrées manquantes signifient non confirmé, et non pas affirmation fausse.

**Une correspondance exacte n'est ni la vérité sémantique ni une preuve de provenance.** Si un contexte identique a été copié ailleurs alors que le référent visé a changé, la relocalisation locale peut réussir. Aucune garantie de vérification de signature, d'authenticité de source, de soutien d'une affirmation, de sûreté de toutes entrées ou d'identité sémantique.

## Philosophie : distinguer sûreté et terminaison

La bibliothèque est issue de recherches sur un moteur de deep research développé indépendamment pour la découverte musicale et les playlists.

- **Sûreté (éviter les confirmations erronées) :** définir les conditions justifiant la confirmation ; quand elles ne peuvent pas être établies, HOLD.
- **Terminaison :** le moteur d'origine utilise deux critères de convergence alternatifs : convergence naturelle, évaluée d'après la progression et les nouvelles découvertes, et convergence mathématique, suivant des conditions de fin définies mathématiquement.

La règle d'arrêt du moteur est un OU : **STOP dès que la convergence naturelle ou mathématique est établie.** Une seule étape sans nouvelle découverte, une source indisponible ou un HOLD individuel ne constituent pas en soi une preuve de convergence.

**Mettre en attente en cas d'incertitude ; arrêter lorsque la convergence est établie.**

Il s'agit du contexte de conception, pas d'une fonctionnalité de ce paquet. Text Anchor Review fournit la vérification exacte locale et les résultats HOLD ; il ne juge pas la convergence du processus global. Ses propriétés internes de terminaison sur texte fini font l'objet distinct de la vérification mathématique conditionnelle décrite ci-dessous. D'autres bibliothèques indépendantes sont en recherche et développement.

## Vérification formelle — périmètre établi

Modèles mathématiques, conditions de vérification contrôlées par machine et tests de régression indépendants étayent la vérification exacte. C'est une **vérification formelle partielle et conditionnelle**, non une preuve machine de toute la bibliothèque Python. Le cœur du MIT 0.1.0a4 est identique octet par octet à l'implémentation étudiée.

| Domaine | Éléments de preuve et portée |
| --- | --- |
| Correction, complétude et unicité | Conditions au niveau du modèle pour correspondance locale exacte, relocalisation unique, confirmation/HOLD mutuellement exclusifs, sous le contrat |
| Terminaison interne et comptage des occurrences | Lemmes locaux KMP de longueur finie arbitraire, invariants de préfixe/repli, partition des fenêtres, contrôle abstrait vérifiés par Z3 ; composition par récurrence mathématique. Bornes de complexité conditionnelles ; aucune borne linéaire inconditionnelle pour la recherche mixte |
| Correspondance avec le code Python | Chemins réels et transitions de boucles sélectionnés issus de l'AST, raffinement limité avec primitives supposées explicitement et initialisation valide |
| Contre-exemples et régression | Mutations délibérées et sorties indépendantes ; 4 227 552 exécutions normales sous Python 3.12/3.13, aucun écart observé. Un test fini n'est pas preuve de toutes les entrées |

Vérifications initiales : 117 obligations, condition niée 92 UNSAT, 23 SAT (atteignabilité/contre-exemples), 2 UNKNOWN. Longueur générale : 54 obligations locales UNSAT ; quatre obligations supplémentaires de contrôle abstrait vérifiées par clauses de Horn contraintes. Chemins de sortie AST : 20 UNSAT, 40 SAT (dont atteignabilité/mutations), 1 UNKNOWN. Raffinement recherche/contrôle du code : 51 UNSAT (46 non vacues, cinq chemins inatteignables), 17 SAT (16 mutations détectées, une hypothèse abstraite manquante). Ces groupes ne s'additionnent pas en nombre de preuves. UNSAT signifie condition niée insatisfiable sous modèle et hypothèses ; SAT et UNKNOWN ne sont pas des preuves réussies. Des témoins explicites valident certaines hypothèses. Solveur et modèle restent dans la base de confiance.

**Limites :** texte immuable valide, Source/Snapshot/Session correctement initialisés, enregistrements fiables conservés indépendamment, sémantique supposée des fonctions natives Python, Unicode, tableaux, expressions régulières, hachage et caches ; ressources finies disponibles. Équivalence complète implémentation/VM, correction générale de la traduction AST, contrôle indépendant du noyau de chaque objet de preuve et bornes inconditionnelles de ressources au pire cas non établis. Cela ne prouve ni absence de collision SHA-256, ni authenticité, ni identité sémantique, ni vérité ; ne prétend pas que les bibliothèques concurrentes n'ont pas de vérification formelle.

## Mesures et réserves

Wheel MIT alpha 0.1.0a4 : 11 398 octets (environ 11 KB) ; distribution source complète 22 413 octets. Aucune dépendance externe d'exécution, service IA externe ou clé API. Préversion ; licence a3 inchangée.

Régression antérieure sous le même contrat : 4 227 552 exécutions normales sous CPython 3.12 et 3.13 sans divergence observée (2 113 776 par interpréteur, pas 4,2 millions de documents réels distincts). Entrées synthétiques, références indépendantes, falsification d'émission et contre-exemples délibérés. Vérifications sous hypothèses explicites ; implémentation complète et primitives non prouvées universellement.

Charge synthétique répétitive dense : 65 536 caractères répétés, 64 513 occurrences chevauchantes, **comptage complet**, sortie identique comparée à une boucle `str.find` chevauchante simple :

| Environnement | Bibliothèque / standard, médianes |
| --- | --- |
| Python 3.12 (antérieur) | 16,90 / 217,69 ms |
| Python 3.13 (antérieur) | 15,93 / 165,82 ms |
| MIT a4 Python 3.12.16 | 16,42 / 206,49 ms (12,57x) |
| MIT a4 Python 3.13.5 | 14,44 / 147,75 ms (10,23x) |

a4 : instantanés préconstruits, cinq lots alternés de trois requêtes. Installation propre de la version téléchargée extérieurement : 40/40 tests par interpréteur. Performance limitée à ce scénario dense à sortie complète, pas garantie. Si seuls statut et position suffisent, Python simple peut être plus rapide. Aucune prétention de nouveauté, supériorité universelle de vitesse ou adoption du marché. Le script `benchmarks/compare_full.py` dans les sources est exécutable après installation et rapporte mesure, comparaison du même contrat, version et taille ; résultats variables. Corpus de recherche privé non distribué.

## Facultatif : combiner avec LangExtract (exemple indépendant)

[LangExtract](https://github.com/google/langextract) identifie les candidats d'extraction et les aligne sur la source. Même avec la correspondance floue et partielle désactivée, une égalité au niveau des tokens peut différer de l'égalité littérale (casse, espaces). Différence de contrat, pas un défaut.

Pour un document, limites et comparaison de tranches Python peuvent suffire. Pour des documents révisés et des enregistrements indépendants, cette bibliothèque ajoute une vérification exacte. Un candidat n'est pas un reçu fiable : valider limites, texte et sélection voulue, puis conserver indépendamment le reçu ; plusieurs occurrences sans sélection faisant autorité restent non confirmées.

Sources complètes : `examples/langextract_example.py`, véritable Resolver de LangExtract 1.7.3 avec sortie JSON fixe (sans appel LLM). Installer séparément `python -m pip install langextract==1.7.3`, installer le wheel, extraire les sources et lancer `python examples/langextract_example.py` à la racine. LangExtract n'est pas une dépendance d'exécution. Sortie :

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

Test Python 3.12.16 contrôlé : le filtre séparé s'accorde avec un oracle indépendant par tranches sur 212/212 cas synthétiques pour chacune des deux politiques Resolver (65 positions littérales uniques confirmées, 139 HOLD, huit positions non récupérées des candidats). Ce ne sont pas 212 extractions acceptées. Sur 150 révisions, quatre originaux mis en attente avant émission ; les deux implémentations (bibliothèque et Python standard avec contrat complet) concordent avec l'oracle pour 146/146 restants (71 confirmations, 75 non-confirmations). Huit mutations volontaires de plages/corps invalides rejetées. API publique `lx.extract` testée avec un modèle local à sortie fixe. Précision de véritables LLM et adoption indépendante en production non établies. Un Python simple peut remplacer ce contrat ; l'avantage est une petite interface empaquetée et testée.

Exemple non officiel testé indépendamment, ni intégration, ni partenariat, ni recommandation par Google. LangExtract dispose de sa propre [licence Apache-2.0](https://github.com/google/langextract/blob/main/LICENSE) ; son code n'est pas redistribué et sa licence n'est pas modifiée.

## Licence et retours

Depuis **0.1.0a4**, [licence MIT](https://opensource.org/license/mit) (SPDX: MIT). Usage commercial/non commercial, modification, redistribution, sous-licence et vente selon les conditions, dont la conservation des avis de droits et permissions. Voir LICENSE et NOTICE. Seulement le logiciel publié et sa documentation ; aucun autre projet ou actif. 0.1.0a3 conserve PolyForm Noncommercial 1.0.0 ; utiliser 0.1.0a4 pour une distribution MIT.

Direction et publication : Yuji Library Project, développé et validé avec assistance IA. Pas d'approbation ni affiliation tierce. Pour un bug : exemple synthétique minimal, version Python, état attendu/réel et reproduction. Ne pas publier de documents confidentiels, identifiants ou données personnelles.

**Yuji Library Project**

*Légère. Exacte. Conçue pour compléter, non remplacer.*
