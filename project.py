from cat import add_category, cat_view
from menu import add_menu, list_menus, delete_menu, admin_menu_view,admin_aggregate_report


def start_project():
    while True:
        print("""
        0 exit
        1 add category
        2 add menu
        3 barchasi (ovqatlar)
        4 admin menu
        5 delete menu
        6 admin (AGGREGATE)
        """)

        user = int(input("tanlang: "))

        if user == 0:
            print("tuxtatildi")
            break

        elif user == 1:
            title = input("category yozing: ")
            add_category(title)

        elif user == 2:
            cat_view()
            cat_id = int(input("category id tanlang: "))
            title = input("Taom nomini yozing: ")
            description = input(f"{title} tariflang: ")
            price = int(input(f"{title} narxini yozing: "))
            add_menu(cat_id, title, description, price)

        elif user == 3:
            list_menus()

        elif user ==4:
            admin_menu_view()

        elif user == 5:
            menu_id = int(input("O‘chiriladigan ovqat ID sini kiriting: "))
            delete_menu(menu_id)
        elif user ==6:
            admin_aggregate_report()


start_project()
