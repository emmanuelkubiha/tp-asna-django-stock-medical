"""
Rôle de ce fichier:
- Enregistre les modèles dans l'interface d'administration Django.

Sans ce fichier:
- Tu ne peux pas gérer tes données métier depuis /admin.
"""

from django.contrib import admin

from .models import Utilisateur, Produit, MouvementStock


# -----------------------------------------------
# Admin Utilisateur
# Affiche login, statut actif, date de création.
# Recherche par login.
# -----------------------------------------------
@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ('id', 'login', 'actif', 'date_creation')
    list_filter = ('actif',)
    search_fields = ('login',)
    ordering = ('login',)


# -----------------------------------------------
# Admin Produit
# Affiche nom, stock, seuil d'alerte, péremption.
# Filtre par date de péremption.
# -----------------------------------------------
@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'quantite_stock', 'seuil_alerte', 'date_peremption')
    list_filter = ('date_peremption',)
    search_fields = ('nom',)
    ordering = ('nom',)


# -----------------------------------------------
# Admin MouvementStock
# Affiche produit, type, quantité, date.
# Filtre par type d'opération.
# -----------------------------------------------
@admin.register(MouvementStock)
class MouvementStockAdmin(admin.ModelAdmin):
    list_display = ('id', 'produit', 'type_mouvement', 'quantite', 'date_mouvement')
    list_filter = ('type_mouvement', 'date_mouvement')
    search_fields = ('produit__nom',)
    ordering = ('-date_mouvement',)
