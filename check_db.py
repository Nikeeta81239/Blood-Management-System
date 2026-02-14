import pymysql

try:
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='dbms123456789@#',
        port=3306
    )
    print("MySQL Connection Successful")
    with conn.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS blood_management")
    print("Database 'blood_management' checked/created")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
