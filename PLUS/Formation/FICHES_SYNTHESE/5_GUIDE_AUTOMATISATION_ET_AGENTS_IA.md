# Guide Méthodique : Automatisation No-Code & Agents IA (Sommet Virtuel)

Cette fiche synthétise les masterclasses du Sommet Virtuel IA (Alegria Academy / Francis Lelong & Thomas Bonnenfant) pour concevoir et déployer des agents autonomes.

---

## 1. Comprendre le Changement de Paradigme : LLM Linéaire vs Agents Autonomes

* **Le modèle classique (ChatGPT conversationnel) :** Vous posez une question, le modèle répond. Vous devez copier-coller manuellement les réponses dans d'autres outils. C'est un assistant passif.
* **Le modèle Agentique :** L'agent dispose d'un objectif, d'une mémoire contextuelle, et surtout d'une **boîte à outils** (connexion à des API, boîtes mail, tableurs, navigateurs web). Il prend des décisions de manière autonome pour accomplir une suite de tâches sans intervention humaine.
* 📸 [Capture : Schéma d'architecture des Agents IA](file:///d:/Formation/Extraits_Coupes/Screenshots/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20%20[SOMMET%20VIRTUEL%20JOUR%201%E2%A7%B85]%20Comment%20d%C3%A9passer%2099%25%20des%20gens%20gr%C3%A2ce%20%C3%A0%20l'IA__Extrait_01__Sch%C3%A9ma%20d'architecture%20des%20agents%20IA.jpg) | 🎬 [Extrait Vidéo](file:///d:/Formation/Extraits_Coupes/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20%20[SOMMET%20VIRTUEL%20JOUR%201%E2%A7%B85]%20Comment%20d%C3%A9passer%2099%25%20des%20gens%20gr%C3%A2ce%20%C3%A0%20l'IA__Extrait_01__Sch%C3%A9ma%20d'architecture%20des%20agents%20IA.mp4)

---

## 2. Atelier Pratique Make / Zapier : Assembler son Premier Agent IA

Le formateur construit en direct un scénario Make complet capable d'espionner automatiquement les publicités concurrentes et de générer des rapports de synthèse.

### Les 4 Piliers du Scénario Make :
1. **Le Déclencheur (Trigger / Webhook) :** Réception d'un email, ajout d'une ligne dans Google Sheets, ou déclencheur temporel programmé (ex: tous les lundis à 8h00).
   - 📸 [Capture : Configuration Webhook](file:///d:/Formation/Extraits_Coupes/Screenshots/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_02__Configuration%20du%20webhook%20et%20des%20triggers.jpg) | 🎬 [Extrait Vidéo](file:///d:/Formation/Extraits_Coupes/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_02__Configuration%20du%20webhook%20et%20des%20triggers.mp4)
2. **Le Nœud de Scraping / Récupération de Données :** Appel à la bibliothèque de publicités ou extraction du texte d'une page concurrente.
   - 📸 [Capture : Architecture des flux](file:///d:/Formation/Extraits_Coupes/Screenshots/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_01__Architecture%20globale%20du%20sc%C3%A9nario%20d'automatisation.jpg) | 🎬 [Extrait Vidéo](file:///d:/Formation/Extraits_Coupes/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_01__Architecture%20globale%20du%20sc%C3%A9nario%20d'automatisation.mp4)
3. **Le Nœud IA (Analyse & Génération) :** Injection du contenu brut dans le modèle de langage avec un prompt précis de détection des angles marketing et des promesses.
   - 📸 [Capture : Nœud IA](file:///d:/Formation/Extraits_Coupes/Screenshots/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_03__N%C5%93ud%20IA%20d'analyse%20des%20publicit%C3%A9s%20concurrentes.jpg) | 🎬 [Extrait Vidéo](file:///d:/Formation/Extraits_Coupes/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_03__N%C5%93ud%20IA%20d'analyse%20des%20publicit%C3%A9s%20concurrentes.mp4)
4. **Le Schéma Global Final :** Le formateur affiche l'architecture complète orchestrée en étoile et invite les participants à la photographier.
   - 📸 [Capture : Scénario Make complet](file:///d:/Formation/Extraits_Coupes/Screenshots/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_04__Sch%C3%A9ma%20complet%20final%20_Recommand%C3%A9%20par%20le%20formateur_.jpg) | 🎬 [Extrait Vidéo](file:///d:/Formation/Extraits_Coupes/6_Sommet_Virtuel_IA/%F0%9F%9F%A3%20[SOMMET%20VIRTUEL%20JOUR%203%E2%A7%B85]%20Installons%20le%20syst%C3%A8me%20IA%20qui%20fait%20tourner%20votre%20activit%C3%A9%20sans%20vous__Extrait_04__Sch%C3%A9ma%20complet%20final%20_Recommand%C3%A9%20par%20le%20formateur_.mp4)
