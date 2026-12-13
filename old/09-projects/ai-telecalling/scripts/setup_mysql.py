"""MySQL setup — run once to create the database."""

import pymysql


def setup():
    print("Connecting to MySQL...")
    conn = pymysql.connect(host="127.0.0.1", port=3306, user="root", password="admin")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS `ai_telecalling` "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    print("Database 'ai_telecalling' ready.")
    cursor.close()
    conn.close()
    print("Done.")


if __name__ == "__main__":
    setup()
