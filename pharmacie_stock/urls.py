"""
Rôle de ce fichier:
- Table de routage principale du projet (admin + routes de l'app stock).

Sans ce fichier:
- Aucune URL ne pointe vers tes vues/pages.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # Routes de l'application stock (inclut accueil, tableau de bord, login/logout)
    path('', include('stock.urls')),
]
