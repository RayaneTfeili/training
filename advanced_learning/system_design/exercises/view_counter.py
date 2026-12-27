"""Exercice 2 : Compteur de vues.

Implementez les methodes de cette classe sans modifier la signature.
"""


class ViewCounter:
    def record_view(self, article_id: str) -> None:
        raise NotImplementedError("Implementez la methode record_view")

    def get_views(self, article_id: str) -> int:
        raise NotImplementedError("Implementez la methode get_views")
