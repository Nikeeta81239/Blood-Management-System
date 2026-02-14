import pymysql

try:
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='dbms123456789@#',
        database='blood_management',
        port=3306
    )
    with conn.cursor() as cursor:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
        tables_to_drop = ['users', 'donors', 'blood_requests', 'contacts']
        for table in tables_to_drop:
            cursor.execute(f"DROP TABLE IF EXISTS {table}")
            print(f"Dropped {table}")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
    conn.commit()
    conn.close()
    print("Conflict tables dropped. Restarting app will recreate them.")
except Exception as e:
    print(f"Error: {e}")
