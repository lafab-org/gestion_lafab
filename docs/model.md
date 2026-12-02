# Modèle

## État

Ce que l'application garde en mémoire tant qu'elle tourne.

- `lecture_paheko` : la Lecture Paheko, ou aucune.
- `lecture_initiations` : la Lecture des initiations, ou aucune.
- `rapprochement` : le Rapprochement des initiations, ou aucun.

## Adhésion

Une inscription d'un membre à l'activité `- Adhésion` de Paheko
(identifiant 1).

- `membre` : le membre inscrit.
- `date` : la date de l'inscription.

- [doublon] Une adhésion est un doublon si une adhésion du même membre
  qui n'est pas un doublon la précède de moins de 30 jours ou a la même
  date.
  - [meme-date] De plusieurs adhésions du même membre à la même date
    qu'aucune adhésion du membre qui n'est pas un doublon ne précède de
    moins de 30 jours, exactement une n'est pas un doublon.

## Historique des adhésions

Les nombres mensuels d'adhésions compilés à la main, pour les années
où Paheko est incomplet : 2016 à 2022.

## Lecture Paheko

Les adhésions lues dans Paheko.

- `adhesions` : les adhésions datées à partir du 1er janvier de
  l'année qui suit la dernière année de l'Historique des adhésions.
- `instant` : la date et l'heure de la lecture.
- `jour` : la date de `instant`, le dernier jour des statistiques.

## Statistiques des adhésions

Calculées à partir de l'Historique des adhésions et de la Lecture
Paheko, pour chaque année de la première année de l'historique à
l'année de `jour`, l'année en cours.

- `mensuel` : pour chaque année et chaque mois, le nombre
  d'adhésions.
  - [historique] Année de l'historique : le nombre de l'historique.
  - [futur] Mois de l'année en cours après celui de `jour` : aucun
    nombre.
  - [paheko] Tout autre mois d'une année hors de l'historique : le nombre d'adhésions de la
    lecture datées de ce mois, doublons exclus.
- `cumul` : pour chaque année et chaque mois, la somme de `mensuel`
  de janvier à ce mois.
- `total` : pour chaque année, la somme de `mensuel`.
- `a_date` : le nombre d'adhésions de l'année en cours jusqu'à `jour`
  inclus, et celui de l'année précédente jusqu'au même jour et mois
  inclus, doublons exclus.
  - [29-fevrier] `jour` un 29 février : l'année précédente jusqu'au
    28 février inclus.

## Catégorie d'initiation

Le domaine d'atelier d'une initiation : bois, métal, souple ou
numérique. Chaque activité Paheko d'initiation, par identifiant, a une
catégorie :

- bois : 20 Initiation assemblage bois, 21 Initiation assemblage main,
  22 Initiation dégau-rabo, 25 Initiation scie à format, 28 Initiation
  tour à bois, 29 Initiation électro-portatif bois, 33 Initiation
  électro-portatif bois NV2 ;
- métal : 27 Initiation soudage électrode enrobée, 30 Initiation
  soudage TIG, 34 Initiation soudage semi-auto ;
- souple : 24 Initiation projet cordonnerie, 32 Initiation couture ;
- numérique : 23 Initiation laser, 31 Initiation impression 3D,
  35 Initiation CNC Maslow.

## Initiation

Une inscription d'un membre à l'une des activités de la Catégorie
d'initiation.

- `id` : l'identifiant Paheko de l'inscription.
- `date` : la date de la séance d'initiation, portée par l'inscription.
- `membre` : le Membre inscrit.
- `activite` : son activité.
- `categorie` : la Catégorie d'initiation de son activité.

## Lecture des initiations

Les initiations lues dans Paheko.

- `initiations` : les initiations datées jusqu'à `jour` inclus.
- `instant` : la date et l'heure de la lecture.
- `jour` : la date de `instant`, le dernier jour des statistiques.
- `libelles` : le Libellé d'activité de chaque activité, lu dans
  Paheko au moment de la lecture.

## Statistiques des initiations

Calculées à partir de la Lecture des initiations, pour chaque année de
l'année de la première initiation à l'année de `jour`, l'année en
cours ; l'année en cours seule s'il n'y a aucune initiation.

- `mensuel` : pour chaque année, chaque mois et chaque catégorie, le
  nombre d'initiations de cette catégorie datées de ce mois.
  - [futur] Mois de l'année en cours après celui de `jour` : aucun
    nombre.
- `total` : pour chaque année et chaque catégorie, la somme de
  `mensuel`.

## Doublons d'initiation

Calculés à partir de la Lecture des initiations.

- `doublons` : les paires de deux de ses initiations qui forment un
  doublon, chacune avec :
  - `membre` : leur membre ;
  - `activite` : leur activité ;
  - `premiere`, `seconde` : la plus ancienne et la plus récente des
    deux initiations.
  - [écart] Deux initiations du même membre et de la même activité
    forment un doublon quand la plus récente est datée strictement
    avant le même jour de l'année suivant la plus ancienne ; deux
    initiations à la même date en forment un. Le jour qui suit d'un an
    un 29 février est libre.
  - [paires] Chaque paire forme son propre doublon, même quand plus de
    deux initiations du même membre à la même activité se suivent.

## Initiations par membre

Calculées à partir de la Lecture des initiations.

- `membres` : chaque membre qui a au moins une de ses initiations,
  avec :
  - `activites` : pour chaque catégorie, le nombre d'activités
    différentes de cette catégorie auxquelles il a au moins une
    initiation ;
  - `total` : la somme de `activites`.

## Membre

Un membre de l'association dans Paheko.

- `numero` : son numéro de membre.
- `nom` : son nom et prénom.
- `email` : son adresse e-mail.

## Billet

Un billet TiBillet, lu dans l'Export des tickets.

- `evenement` : le nom de l'événement (`event_name`).
- `date` : la date de l'événement (`event_datetime`, `JJ/MM/AAAA HH:MM`).
- `email` : l'e-mail de la personne (`email`).

## Ligne de caisse

Une ligne d'une note de la caisse Paheko.

- `libelle` : le nom saisi à la vente, modifiable librement.
- `quantite` : le nombre d'unités vendues.
- `categorie` : la catégorie du produit vendu.
- `ouverture` : la date d'ouverture de la note.
- `membre` : le Membre lié à la note, ou aucun.
- `nom` : le nom de la note.

## Libellé d'activité

Le libellé, dans Paheko, d'une activité de la Catégorie d'initiation.

## Mot-clé d'activité

Un texte qui désigne une activité d'initiation dans le libellé d'une
vente :

- 27 : « électrode » ;
- 30 : « tig » ;
- 34 : « semi-auto » ;
- 23 : « laser » ;
- 31 : « impression 3d » ;
- 35 : « maslow » ;
- 22 : « dégau » ;
- 25 : « scie » ;
- 28 : « tour » ;
- 29 : « électroportatif », « électro-portatif » ;
- 33 : « tock », « nv2 » ;
- 24 : « cordonnerie » ;
- 32 : « couture ».

## Vente d'initiation

Un billet TiBillet, ou une ligne de caisse de la catégorie
« D - Initiations », que les
formateurs n'ont pas forcément enregistrée dans Paheko.

- `source` : `TiBillet` ou `Caisse`.
- `libelle` : le nom de l'événement TiBillet ou de la ligne de caisse.
- `date` : la date retenue pour la séance.
- `email` : l'e-mail du billet ; vide pour la caisse.
- `membre` : le membre Paheko qui suit l'initiation, s'il est connu.
- `nom` : le nom de la note de caisse, ou vide ; vide pour un billet.
- `activite` : l'activité Paheko d'initiation, si elle est connue.
- `remarque` : une information utile à la relecture, ou vide.

## Export des tickets

Le fichier JSON des tickets exporté de TiBillet par l'utilisateur :
une liste de Billets.

## Rapprochement des initiations

Les Ventes d'initiation d'un mois choisi qui manquent dans Paheko, à
faire relire par les formateurs puis importer dans Paheko.

- `mois` : le mois choisi.
- `lignes` : les Ventes d'initiation, dans l'ordre du fichier à
  importer.
- `libelles` : le Libellé d'activité de chaque activité, lu dans
  Paheko au moment du rapprochement.
