import os
import sqlite3
import subprocess
import sys


def create_test_data(root):
    """
    Creates a fake directory structure with files:
    root/
      milk/
        a.jpg
      cheese/
        b.jpg
    """
    (root / "milk").mkdir()
    (root / "cheese").mkdir()

    (root / "milk" / "a.jpg").write_text("img")
    (root / "cheese" / "b.jpg").write_text("img")


def run_script(db_path, data_path):
    env = {
        **os.environ,
        "DB_PATH": str(db_path),
        "DATA_PATH": str(data_path),
    }

    subprocess.run(
        [sys.executable, "main.py"],
        env=env,
        check=True,
    )


def test_main_script_creates_valid_database(tmp_path):
    # --- arrange ---
    data_path = tmp_path / "data"
    data_path.mkdir()
    create_test_data(data_path)

    db_path = tmp_path / "test.db"

    # --- act ---
    run_script(db_path, data_path)

    # --- assert ---
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # tables exist
    cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )
    tables = {row[0] for row in cur.fetchall()}

    assert "products" in tables
    assert "tags" in tables
    assert "product_tags" in tables

    # there are products
    cur.execute("SELECT COUNT(*) FROM products")
    assert cur.fetchone()[0] == 2

    # there are tags
    cur.execute("SELECT COUNT(*) FROM tags")
    assert cur.fetchone()[0] == 2

    # there are connections
    cur.execute("SELECT COUNT(*) FROM product_tags")
    assert cur.fetchone()[0] == 2

    conn.close()


def test_script_is_idempotent(tmp_path):
    """
    Restarting does not create duplicate tags
    """
    data_path = tmp_path / "data"
    data_path.mkdir()
    create_test_data(data_path)

    db_path = tmp_path / "test.db"

    # first launch
    run_script(db_path, data_path)
    # second launch
    run_script(db_path, data_path)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM tags")
    assert cur.fetchone()[0] == 2

    conn.close()
