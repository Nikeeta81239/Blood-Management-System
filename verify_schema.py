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
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print("Tables in 'blood_management':", tables)
        for table in tables:
            cursor.execute(f"DESCRIBE {table[0]}")
            print(f"\nSchema for {table[0]}:")
            for col in cursor.fetchall():
                print(col)
    conn.close()
except Exception as e:
    print(f"Error: {e}")
