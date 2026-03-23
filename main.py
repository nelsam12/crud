from consts import MENUS
from service import afficher_tous_les_produits, ajouter_produit, supprimer_un_produit
from utils import display_menu

if __name__ == "__main__":
    while True:
        print("BIENVENUE")
        display_menu(menus=MENUS)
        print("0. Quitter")
        choix = input("--> ")
        # clear()
        match choix:
            case '1':
               ajouter_produit()
                # clear()
            case '2':
                afficher_tous_les_produits()
            case '3':
                supprimer_un_produit()
            case '0':
                print("Au revoir !!!")
                break
            case _:
                print("Choix invalide !")
                # pause
                # clear()
                continue
   