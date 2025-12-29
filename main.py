# This is a sample Python script.

import sqlite3
import os
import random


print("Start script")

# "C:\Python\Projects\arcive_auto_parts\car parts\test"
#path = r"C:\Python\Projects\arcive_auto_parts\car parts\test"
DEFAULT_PATH = r"C:\Python\Projects\arcive_auto_parts\car parts\test"
path = os.getenv("DATA_PATH", DEFAULT_PATH)

directories = [
    name for name in os.listdir(path)
    if os.path.isdir(os.path.join(path, name))
]

DB_PATH = os.getenv("DB_PATH", "db.sqlite3")

with sqlite3.connect(DB_PATH) as conn:
    cursor = conn.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS products (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   description TEXT NOT NULL,
                   path_to_image TEXT NOT NULL,
                   price_per_unit REAL NOT NULL,
                   available_in_stock REAL NOT NULL
                   )
               """    )

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tags (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tag TEXT UNIQUE
        )
            """     )

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_tags (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER NOT NULL,
        tag_id INTEGER NOT NULL,
        UNIQUE(product_id, tag_id)
        )
            """     )

    for name in directories:

        #creating new tag if this tag is not exists

        cursor.execute(
            "INSERT OR IGNORE INTO tags VALUES (NULL,?)",
            (name,)
        )
        cursor.execute(
            "SELECT id FROM tags WHERE tag = ?",
            (name,)
        )
        tag_id = cursor.fetchone()[0]


        # creating row and record to table

        description = f"the best {name} in the world"

        #creating an absolute path to an image
        path_to_dir = os.path.join(path, name)
        list_of_files = [
            f_name for f_name in os.listdir(path_to_dir)
            if os.path.isfile(os.path.join(path_to_dir, f_name))
        ]
        if not list_of_files:
            continue
        file_name = random.choice(list_of_files)
        path_to_image = os.path.join(path_to_dir, file_name)


        price_per_unit = random.randint(150, 100555)/100
        available_in_stock = random.randint(0, 100)

        row_data=(name, description, path_to_image, price_per_unit, available_in_stock)

        cursor.execute(
                    """INSERT INTO products (name, description, path_to_image,                    
                        price_per_unit, available_in_stock) VALUES ( ?, ?, ?, ?, ?)""",
                    row_data
        )
        product_id = cursor.lastrowid

        # adding a record to the product_tags table
        cursor.execute(
            "INSERT OR IGNORE INTO product_tags VALUES (NULL,?,?)",
            (product_id, tag_id)
        )


print("End script")

