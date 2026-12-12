"""
import mysql.connector

# ایجاد اتصال به سرور MySQL
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="your_password"
)

# ایجاد یک کORSOR برای اجرای دستورات SQL
mycursor = mydb.cursor()

# دریافت لیست پایگاه داده‌های موجود
mycursor.execute("SHOW DATABASES")
databases = [db[0] for db in mycursor]

# بررسی وجود پایگاه داده
if "mydatabase" not in databases:
    mycursor.execute("CREATE DATABASE mydatabase")
    print("Database created successfully!")
else:
    print("Database already exists.")
"""
import mysql.connector

# ایجاد اتصال به سرور MySQL
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="your_password"
)

# ایجاد یک کORSOR برای اجرای دستورات SQL
mycursor = mydb.cursor()

# حذف پایگاه داده اگر وجود دارد
mycursor.execute("DROP DATABASE IF EXISTS mydatabase")

# ایجاد پایگاه داده جدید
mycursor.execute("CREATE DATABASE mydatabase")

print("Database recreated successfully!")