# Scénarios

## Premier lancement

Le fichier `.env` contient des identifiants Paheko valides.

- L'utilisateur lance `uv run gestion-lafab`.
- Le navigateur ouvre la page d'accueil, qui affiche
  `Connecté à https://lafab.paheko.cloud.`
- Il clique sur `Tester à nouveau` : la page affiche
  `Test en cours…`, puis de nouveau le même message.

## Consulter les adhésions

Le fichier `.env` contient des identifiants Paheko valides ; Paheko
contient des adhésions de l'année en cours.

- Depuis la page d'accueil, l'utilisateur clique sur `Adhésions`.
- La page affiche `Lecture de Paheko…`, puis l'heure de la lecture,
  l'Indicateur, les deux graphiques et le Tableau mensuel, de
  l'année en cours à 2016.
- Il revient à l'accueil puis rouvre `Adhésions` : l'heure de la
  lecture n'a pas changé.
- Il clique sur `Actualiser` : l'heure de la lecture est celle du
  clic.

## Consulter les initiations

Le fichier `.env` contient des identifiants Paheko valides ; Paheko
contient des initiations de l'année en cours.

- Depuis la page d'accueil, l'utilisateur clique sur `Initiations`.
- La page affiche `Lecture de Paheko…`, puis l'heure de la lecture,
  les deux graphiques et le Tableau mensuel des initiations, du mois
  en cours à janvier de l'année de la première initiation.
- Il clique sur `Actualiser` : l'heure de la lecture est celle du
  clic.

## Préparer l'import des initiations

Le fichier `.env` contient des identifiants Paheko valides ; on est
en novembre 2026. Les seules ventes d'initiation d'octobre sont :
- dans l'export des tickets de TiBillet, un billet pour l'événement « Initiation à la découpeuse laser »,
  à l'e-mail d'un seul membre, sans inscription Paheko à l'initiation
  laser à cette date ;
- en caisse, une ligne « Autre initiation en groupe 3h » de catégorie
  « D - Initiations » et de quantité 1.

- Depuis la Page des initiations, l'utilisateur clique sur
  `Rapprochement`.
- Il choisit octobre, l'export des tickets de TiBillet, et clique sur
  `Rapprocher`.
- La page affiche `2 initiations à ajouter pour octobre 2026.` et les
  deux lignes ; celle de la caisse, sans activité, est mise en
  évidence.
- Il clique sur `Télécharger le CSV` et obtient
  `rapprochement-initiations-2026-10.csv`.

## Site malveillant

Abus de l'acteur « site web malveillant » de /security/acteurs, contre
les menaces /security/menaces/lecture-paheko,
/security/menaces/relecture,
/security/menaces/lecture-tibillet et
/security/menaces/faux-rapprochement.

Le fichier `.env` contient des identifiants Paheko valides ; un
Rapprochement des initiations a été fait.

- Le site envoie au serveur une requête d'un autre hôte (DNS
  rebinding), puis une requête d'une autre origine, puis une requête
  intersite : chacune est refusée.
- La Page des initiations affiche toujours le Rapprochement fait avant,
  et Paheko n'a reçu aucune requête de plus.
