#!/usr/bin/env python
"""
Rôle de ce fichier:
- Point d'entrée des commandes Django (runserver, migrate, createsuperuser...).

Sans ce fichier:
- Impossible de piloter le projet facilement en ligne de commande.
"""
import os
import sys


def main():
    """Exécute les commandes d'administration Django."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacie_stock.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Impossible d'importer Django. Vérifie qu'il est bien installé "
            "et disponible dans la variable d'environnement PYTHONPATH. "
            "As-tu oublié d'activer l'environnement virtuel ?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
