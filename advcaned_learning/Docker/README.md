# Docker

Docker permet d'exécuter une application dans un environnement isolé appelé conteneur.

## Concepts importants

- Une image est un modèle immuable contenant le système, les dépendances et l'application.
- Un conteneur est une instance en cours d'exécution basée sur une image.
- Un `Dockerfile` décrit comment construire une image.
- Docker Compose permet de démarrer plusieurs conteneurs avec un seul fichier.
- Un volume conserve des données au-delà de la suppression d'un conteneur.

## Utilisation

Construire une image :

```powershell
docker build -t fastapi-training ./advcaned_learning/Docker/solutions/01_static_api
```

Démarrer le conteneur :

```powershell
docker run --rm -p 8000:8000 fastapi-training
```

Arrêter Docker Compose :

```powershell
docker compose down
```

## Structure

- `exercises/` : Dockerfiles à compléter.
- `solutions/` : images Docker et configuration Compose complètes.

## Exercices

1. Construire une image FastAPI.
2. Démarrer une application avec Docker Compose.

Ces exercices sont volontairement limités : dans Docker, on construit généralement une image une fois, puis on la réutilise pour créer plusieurs conteneurs.
