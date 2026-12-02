# Modèle de menaces

Le poste de l'utilisateur est de confiance : ses programmes et ses
comptes ne sont pas des acteurs.

## Actifs

- Les données de l'instance Paheko, où qu'elles soient : dans Paheko,
  en mémoire, dans les pages ou dans le CSV du rapprochement.
- Les données de l'instance TiBillet, où qu'elles soient : dans
  l'Export des tickets, en mémoire, dans les pages ou dans le CSV du
  rapprochement.

## Acteurs

- Un site web malveillant, ouvert dans le navigateur de l'utilisateur
  pendant que l'application tourne.

## Frontières

- Navigateur : les requêtes que le navigateur de l'utilisateur envoie
  au serveur local ; un site web malveillant.

## Menaces

### Navigateur

- [lecture-paheko] Un site lit les données Paheko affichées ou
  téléchargées.
  - Acceptée : les données Paheko affichées ou téléchargées, quand
    l'utilisateur visite le site pendant que l'application tourne.
- [relecture] Un site relance une lecture de Paheko.
  - Acceptée : une lecture à jour, que l'utilisateur aurait pu lancer.
- [lecture-tibillet] Un site lit les données TiBillet du
  rapprochement en mémoire.
  - Acceptée : le dernier rapprochement, quand l'utilisateur visite le
    site pendant que l'application tourne.
- [faux-rapprochement] Un site remplace le rapprochement en mémoire
  (faux Export des tickets, aucun export ou autre mois), qui fausse les
  données Paheko après import du CSV.
  - Acceptée : des lignes fausses ou manquantes dans le CSV, que
    l'utilisateur relit une à une avant tout import dans Paheko.
