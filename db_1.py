from model import Produit

produits = []
next_id = 0

# def get_all_products(products = produits):
#     for produit in products:
#         print(produit)
        

def get_item_by_id(id:int, items = produits):
    for item in items:
        if item.id == id:
            return item
    return None

def get_pos_by_id(id:int, items = produits):
    for i in range(len(items)):
         if items[i].id == id:
            return i
    return -1
        


# Create
def add_product(produit : Produit):
    longeur_prec = len(produits)
    next_id+=1
    produit.set_id(next_id)
    produits.append(produit)
    longeur_actu = len(produits)
    return longeur_actu > longeur_prec


# Read
def get_all_products():
    return produits
  
    
# Update
 
 
# Delete
def delete_product(id:int):
    postition = get_pos_by_id(id)
    product_deleted = False
    if postition != -1:
        product_deleted = True
        produits.pop(postition)
    return product_deleted

# Code métier

   
# Paramètre par defaut


