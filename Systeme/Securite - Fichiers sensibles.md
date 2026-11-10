---
date: 2026-09-04
tags: [securite, secrets, confidentialite]
theme: hygiene-numerique
source: "Audit local"
---

Certaines notes personnelles, notamment une note longue de profil et un fichier `key-file.keyx`, contiennent ou peuvent contenir des secrets, tokens, mots de passe ou identifiants. Leur contenu n'a pas ete copie dans ce coffre.

Action recommandee : deplacer ces secrets vers un gestionnaire dedie, regenerer les tokens exposes si necessaire, puis conserver seulement un pointeur non sensible. Ne jamais indexer automatiquement les fichiers de credentials, `.env`, clefs, dumps ou journaux contenant des tokens.

Liens : [[00_SYSTEM_PROMPT]], [[MOC - Securite et hygiene des donnees]].
