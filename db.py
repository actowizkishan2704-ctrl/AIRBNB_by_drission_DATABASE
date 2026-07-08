import mysql.connector as my_conn

conn=my_conn.connect(
    host='localhost',
    user='root',
    password='actowiz',
)

cursor=conn.cursor(dictionary=True)

cursor.execute("""CREATE DATABASE IF NOT EXISTS airbnb""")
conn.connect(database='airbnb')

cursor.execute("""CREATE TABLE IF NOT EXISTS hotel_urls(id INT AUTO_INCREMENT PRIMARY KEY ,
               hotels_url TEXT,
               status bool default false)""")

print("crate db sucessfully")




