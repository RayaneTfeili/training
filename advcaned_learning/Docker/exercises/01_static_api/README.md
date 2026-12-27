# Exercice Docker 1 : Construire une image FastAPI

Complète `Dockerfile` pour installer les dépendances et démarrer l'application.

Contraintes :

- Utiliser une image Python officielle.
- Copier les fichiers nécessaires.
- Installer `fastapi` et `uvicorn`.
- Exposer le port `8000`.
- Démarrer avec `uvicorn app:app --host 0.0.0.0 --port 8000`.

Commandes attendues :

```powershell
docker build -t fastapi-exercise .
docker run --rm -p 8000:8000 fastapi-exercise
```
