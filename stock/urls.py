"""
Rôle de ce fichier:
- Déclare toutes les URLs de l'application stock.

Sans ce fichier:
- Impossible d'accéder aux pages via le navigateur.

URLs disponibles:
  /                       -> accueil (publique)
  /connexion/             -> formulaire de connexion
  /deconnexion/           -> déconnexion
  /tableau-de-bord/       -> dashboard (protégé)
  /produits/              -> liste des produits
  /produits/ajouter/      -> ajouter un produit
  /produits/<id>/supprimer/ -> supprimer un produit
  /mouvements/            -> liste des mouvements
  /mouvements/ajouter/    -> enregistrer entrée/sortie
"""

from django.urls import path

from . import views

urlpatterns = [
    # ---- Publique ----
    path('', views.connexion, name='accueil'),
    path('connexion/', views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),

    # ---- Protégées (session requise) ----
    path('tableau-de-bord/', views.tableau_bord, name='tableau_bord'),

    # Produits
    path('produits/', views.liste_produits, name='liste_produits'),
    path('produits/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('produits/<int:pk>/modifier/', views.modifier_produit, name='modifier_produit'),
    path('produits/<int:pk>/supprimer/', views.supprimer_produit, name='supprimer_produit'),

    # Mouvements de stock
    path('mouvements/', views.liste_mouvements, name='liste_mouvements'),
    path('mouvements/ajouter/', views.ajouter_mouvement, name='ajouter_mouvement'),
]
