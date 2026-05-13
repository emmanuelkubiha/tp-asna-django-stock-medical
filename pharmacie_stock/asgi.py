"""
Rôle de ce fichier:
- Point d'entrée ASGI (utile pour serveurs asynchrones/temps réel).

Sans ce fichier:
- Déploiement ASGI impossible.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacie_stock.settings')

application = get_asgi_application()
