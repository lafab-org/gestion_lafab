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
  - Mitigated: requêtes d'un autre hôte, d'une autre origine ou intersites refusées.
    - /operations/generalites/hote
    - /operations/generalites/origine
    - /operations/generalites/intersite
- [relecture] Un site relance une lecture de Paheko.
  - Mitigated: requêtes d'un autre hôte, d'une autre origine ou intersites refusées.
    - /operations/generalites/hote
    - /operations/generalites/origine
    - /operations/generalites/intersite
- [lecture-tibillet] Un site lit les données TiBillet du
  rapprochement en mémoire.
  - Mitigated: requêtes d'un autre hôte, d'une autre origine ou intersites refusées.
    - /operations/generalites/hote
    - /operations/generalites/origine
    - /operations/generalites/intersite
- [faux-rapprochement] Un site remplace le rapprochement en mémoire
  (faux Export des tickets, aucun export ou autre mois), qui fausse les
  données Paheko après import du CSV.
  - Mitigated: requêtes d'un autre hôte, d'une autre origine ou intersites refusées.
    - /operations/generalites/hote
    - /operations/generalites/origine
    - /operations/generalites/intersite
