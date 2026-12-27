# FastAPI

FastAPI est un framework Python permettant de créer des API HTTP rapidement et avec validation des données automatique.

## Concepts importants

- Une route est une fonction associée à une méthode HTTP et un chemin.
- Un modèle Pydantic décrit les données attendues dans une requête.
- `HTTPException` permet de retourner une erreur HTTP claire.
- `TestClient` permet de tester une API sans lancer un serveur réel.
- Uvicorn est le serveur ASGI utilisé pour démarrer l'application.

## Les principales méthodes HTTP

Une API REST utilise généralement les méthodes suivantes :

| Méthode | Utilisation | Exemple | Réponse fréquente |
|---|---|---|---|
| `GET` | Lire une ressource | `GET /tasks` | `200 OK` |
| `GET` | Lire une ressource précise | `GET /tasks/1` | `200 OK` ou `404 Not Found` |
| `POST` | Créer une ressource | `POST /tasks` | `201 Created` |
| `PUT` | Remplacer complètement une ressource | `PUT /tasks/1` | `200 OK` |
| `PATCH` | Modifier seulement certains champs | `PATCH /tasks/1` | `200 OK` |
| `DELETE` | Supprimer une ressource | `DELETE /tasks/1` | `204 No Content` |

`PUT` et `PATCH` sont tous les deux utilisés pour modifier une ressource :

- `PUT` remplace la ressource complète. Tous les champs obligatoires doivent être envoyés.
- `PATCH` modifie uniquement les champs présents dans la requête.

Exemple avec une tâche :

```json
{
  "title": "Apprendre FastAPI",
  "done": false
}
```

Exemple de mise à jour avec `PATCH` :

```json
{
  "done": true
}
```

Seul le champ `done` est modifié. Avec `PUT`, il faudrait normalement renvoyer aussi `title`.

## Chemins, paramètres et corps

Une requête peut transmettre des données à trois endroits principaux :

### Paramètre de chemin

```http
GET /tasks/12
```

```python
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return {"id": task_id}
```

Le `12` devient la valeur du paramètre `task_id`.

### Paramètre de requête

```http
GET /tasks?done=false
```

```python
@app.get("/tasks")
def list_tasks(done: bool | None = None):
    return {"done": done}
```

Les paramètres après `?` sont appelés query parameters.

### Corps JSON

```http
POST /tasks
Content-Type: application/json

{
  "title": "Apprendre FastAPI"
}
```

```python
from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    return task
```

## Codes de statut HTTP importants

- `200 OK` : requête réussie.
- `201 Created` : une nouvelle ressource a été créée.
- `204 No Content` : l'opération a réussi, mais aucune réponse n'est renvoyée.
- `400 Bad Request` : les données ou la requête sont invalides.
- `404 Not Found` : la ressource demandée n'existe pas.
- `422 Unprocessable Entity` : le corps JSON est valide, mais ne respecte pas le modèle Pydantic.
- `500 Internal Server Error` : erreur interne du serveur.

## Utilisation

Depuis la racine du dépôt :

```powershell
python -m pip install -r advcaned_learning\FastAPI\requirements.txt
uvicorn advcaned_learning.FastAPI.solutions.hello_api:app --reload
```

Ouvre ensuite :

- Documentation Swagger : http://127.0.0.1:8000/docs
- Documentation ReDoc : http://127.0.0.1:8000/redoc

Attention : lors de l'utilisation de `--reload`, FastAPI redémarre l'application automatiquement après une modification.

## Structure

- `exercises/` : fichiers à compléter.
- `solutions/` : implémentations complètes.
- `test_solutions.py` : tests des solutions.

## Exercices

1. Créer une API minimale avec une route de santé.
2. Construire une API CRUD en mémoire.
3. Valider une requête avec Pydantic et gérer les erreurs HTTP.

## Tests

```powershell
python -m unittest -v advcaned_learning.FastAPI.test_solutions
```
