try:
    from db import cursor

    print("Database Connected")

    cursor.execute("SELECT * FROM users")

    data = cursor.fetchall()

    print("Total Records:", len(data))

    for row in data:
        print(row)

except Exception as e:
    print("ERROR:")
    print(e)