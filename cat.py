from connection import get_connection


def add_category(title):
    connect=get_connection()
    cursor=connect.cursor()
    cursor.execute("""
    insert into category (title)
    values (%s)""",(title,))

    connect.commit()
    print(f"{title} category yaraldi")

def cat_view():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
    select * from category
    """)
    cats=cursor.fetchall()
    for data in cats:
        print(f"ID {data[0]} title {data[1]}")