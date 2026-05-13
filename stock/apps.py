"""
Rôle de ce fichier:
- Déclare la configuration de l'application Django `stock`.

Sans ce fichier:
- L'app peut être mal initialisée ou moins configurable.
"""

from django.apps import AppConfig


class StockConfig(AppConfig):
    name = 'stock'
