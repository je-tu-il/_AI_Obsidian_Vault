---
date: 2026-09-04
tags: [systeme, gouvernance, obsidian]
theme: gouvernance-de-la-memoire
---

# Role de cette base

Cette base Obsidian est une memoire de contexte pour une IA future. Elle doit comprendre les habitudes, projets, outils, et contraintes de l'utilisateur sans recopier de donnees secretes.

## Regles de lecture et de mise a jour

- Lire d'abord les MOC pertinents, puis seulement les notes atomiques necessaires.
- Respecter un concept par note et privilegier les liens `[[ ]]`.
- Ne jamais importer mots de passe, tokens, cles privees, numeros sensibles, contenu de fichiers `.env`, ou donnees personnelles non necessaires.
- Les sources originales restent en lecture seule. Toute ecriture est limitee a `E:\_AI_Obsidian_Vault\`.
- Conserver la provenance et la date dans le frontmatter.
- Ne pas deduire un fait personnel avec certitude lorsqu'il provient seulement d'un nom de dossier ou d'un logiciel.
- Ajouter une note atomique plutot que gonfler une note existante.
- Mettre a jour les MOC apres chaque ajout.

## Traitement de `[[01_A_TRIER]]`

Lorsqu'une requete API utilise la boite de reception, isoler chaque concept, creer ou mettre a jour les notes atomiques correspondantes, ajouter les liens bidirectionnels, puis purger uniquement le texte effectivement traite. Conserver dans le registre la date et les concepts traites. Ne jamais purger une ligne incertaine.

## Priorite de contexte

1. Contraintes de securite et preferences explicites.
2. Projet ou objectif courant.
3. Structure des etudes et projets.
4. Outils et habitudes de travail.
5. Suggestions et hypotheses, toujours marquees comme telles.
