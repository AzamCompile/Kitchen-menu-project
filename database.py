from connection import get_connection

def create_cat():
    connect=get_connection()
    cursor=connect.cursor()
    cursor.execute("""
    create table if not exists
    category(
    id serial primary key,
    title varchar(100) unique)
    """)
    connect.commit()
    print('Table yaraldi')


def create_menu():
    conect=get_connection()
    cursor = conect.cursor()
    cursor.execute("""
    create table if not exists
    menu(
    id serial primary key,
    cat_id int references category(id),
    title varchar(100) unique,
    description text,
    price int check(price>0))
    """)
    conect.commit()
    print("Table yaraldi")

create_cat()
create_menu()