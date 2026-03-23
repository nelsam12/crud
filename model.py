class Produit:
    
    # next_id = 0 # attributs de classe
    
    def __init__(self, libelle:str, prix:float, quantite:int, id = 0):
        self.id = id 
        # condition ? valeur_vraie : valeur_fausse
        self.libelle = libelle
        self.prix = prix
        self.quantite = quantite
        # self.__id = Produit.get_next_id()
        

    
    def set_id(self, id:int):
        self.id=id
    
    # Gérer l'affichage d'un produit
    def __str__(self):
        return f"Produit [id = {self.id} ,libelle = {self.libelle}, prix = {self.prix}, quantite = {self.quantite}]"
    
    
    def get_libelle(self):
        return self.libelle
    
    def toDict(self):
        return {"id":self.id, "libelle": self.libelle, "prix" : self.prix, "quantite" : self.quantite}
    
    # @classmethod
    # def get_next_id(cls):
    #     cls.next_id += 1
    #     return cls.next_id