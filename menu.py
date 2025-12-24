from connection import get_connection


def add_menu(cat_id,title,description,price):
    connect=get_connection()
    cursor=connect.cursor()
    cursor.execute("""
    insert into menu (cat_id,title,description,price)
    values (%s,%s,%s,%s)""",(cat_id,title,description,price))
    connect.commit()
    print("add menu")



def delete_menu(menu_id):
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute(
        "DELETE FROM menu WHERE id = %s",
        (menu_id,)
    )
    connect.commit()
    print("Ovqat ochirildi")

# delete_menu(1)


def list_menus():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT id, title, description, price
        FROM menu
        ORDER BY id
    """)
    menus = cursor.fetchall()

    if not menus:
        print("Hozircha ovqatlar yo‘q.")
        return

    print("Barcha ovqatlar:")
    for m in menus:
        print(f"ID: {m[0]} | Nomi: {m[1]} | Tavsif: {m[2]} | Narxi: {m[3]} so‘m")

# list_menus()



def admin_menu_view():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT
            m.title,
            m.price,
            c.title
        FROM menu m
        INNER JOIN category c
            ON m.cat_id = c.id
    """)

    rows = cursor.fetchall()
    if not rows:
        print("Ma'lumot topilmadi")
        return

    print("\nADMIN KO‘RINISHI:")
    for r in rows:
        print(f"Ovqat: {r[0]} | Narx: {r[1]} | Kategoriya: {r[2]}")

# admin_menu_view()





def admin_aggregate_report():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT
            COUNT(*) AS total_foods,
            MAX(price) AS max_price,
            MIN(price) AS min_price
        FROM menu
    """)
    stats = cursor.fetchone()

    cursor.execute("""
        SELECT
            c.title,
            COUNT(m.id)
        FROM category c
        INNER JOIN menu m
            ON m.cat_id = c.id
        GROUP BY c.title
    """)
    categories = cursor.fetchall()

    print(f"Jami ovqatlar: {stats[0]}")
    print(f"O‘rtacha narx: {int(stats[1])} so‘m")
    print(f"Eng qimmat ovqat: {stats[2]} so‘m")


    print("Kategoriyalar bo‘yicha ovqatlar soni:")
    for c in categories:
        print(f"{c[0]} → {c[1]} ta")

# admin_aggregate_report()