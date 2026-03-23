from tinydb import TinyDB, Query

from model import Produit
db = TinyDB('db.json')


import uuid
import datetime


# Create
def add_product(produit : Produit):
    produit.set_id(int(uuid.uuid1()))
    return db.insert(produit.toDict()) != None



# Read
def get_all_products() ->list[list]:
    products_documents = db.all()
    return [Produit(id=p.get('id'), 
                    libelle=p.get('libelle'), 
                    prix=p.get('prix'),
                    quantite=p.get('quantite')) for p in products_documents]
  
    
# Update
 
 
# Delete
def delete_product(id:int):
    # db.remove()
    pass