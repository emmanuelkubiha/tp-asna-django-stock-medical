"""
Rôle de ce fichier:
- Définit les tables métier (catégorie, produit, fournisseur, mouvement).

Sans ce fichier:
- Pas de structure métier propre côté Django ORM.
"""

from django.db import models


# -----------------------------------------------
# Modèle Utilisateur
# Correspond à la table `utilisateur` dans MySQL.
# Gère login et mot de passe (hashé SHA-256).
# -----------------------------------------------
class Utilisateur(models.Model):
    login = models.CharField(max_length=100, unique=True)
    mot_de_passe = models.CharField(max_length=255)
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'utilisateur'  # nom exact de la table MySQL
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'

    def __str__(self):
        return self.login


# -----------------------------------------------
# Modèle Produit
# Correspond à la table `produit` dans MySQL.
# Gère le stock disponible et la date de péremption.
# -----------------------------------------------
class Produit(models.Model):
    nom = models.CharField(max_length=150)
    quantite_stock = models.IntegerField(default=0)
    seuil_alerte = models.IntegerField(default=5)  # alerte si stock < seuil
    date_peremption = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'produit'
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'

    def __str__(self):
        return self.nom


# -----------------------------------------------
# Modèle MouvementStock
# Correspond à la table `mouvement_stock` dans MySQL.
# Enregistre chaque entrée ou sortie de stock.
# -----------------------------------------------
class MouvementStock(models.Model):
    ENTREE = 'entree'
    SORTIE = 'sortie'
    TYPE_CHOICES = [
        (ENTREE, 'Entrée'),
        (SORTIE, 'Sortie'),
    ]

    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    type_mouvement = models.CharField(max_length=10, choices=TYPE_CHOICES)
    quantite = models.IntegerField()
    date_mouvement = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'mouvement_stock'
        verbose_name = 'Mouvement de stock'
        verbose_name_plural = 'Mouvements de stock'

    def __str__(self):
        return f"{self.type_mouvement} - {self.produit.nom} ({self.quantite})"
