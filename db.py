import mysql.connector

conn = mysql.connector.connect(

    host="localhost",

    user="root",

    password="root",

    database="naga_erp"

)

cursor = conn.cursor(dictionary=True)
