from db_1 import delete_product
from model import Produit
from tabulate import tabulate

from repository import add_product, get_all_products


def creer_produit() -> Produit:
    """
    Permet de créer un produit
    """
    libelle_produit = input("Libelle du produit ? ")
    prix_produit = float(input("Prix du produit ? "))
    quantite_produit = int(input("Quantité du produit ? "))
    return Produit(libelle_produit, prix_produit, quantite_produit)


def ajouter_produit():
    produit = creer_produit()
    isadded = add_product(produit)
    if isadded:
        print(f"Produit avec l'id {produit.id} ajouté avec succès")
    else:
        print("Erreur d'ajout")


def afficher_tous_les_produits():
    produits = get_all_products()

    products_list = [[p.id, p.libelle, p.prix, p.quantite] for p in produits]
    print(tabulate(products_list, headers=['id', 'libelle', 'prix', 'quantité']))
    
    
def supprimer_un_produit():
    afficher_tous_les_produits()
    id = int(input("Donnez l'id du produit ? "))
    deleted = delete_product(id)
    if deleted:
        print(f"Produit avec l'id {id} supprimé avec succès")
    else:
        print("Produit introuvable")
    