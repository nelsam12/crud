def display_menu(menus: list[str], symb = '.'):
    for index,menu in enumerate(menus, start=1):
        print(f"{index}{symb} {menu}")