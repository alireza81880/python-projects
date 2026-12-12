import os
from random import randint

# تنظیم رنگ کنسول (برای ویندوز)
os.system('color a')

# دریافت رمز عبور از کاربر
u_pass = input("Enter your password: ")

# لیست کاراکترهای مجاز
pas = ['a', 'b', 'c', 'd', 'e', 'f',
       'g', 'h', 'i', 'j', 'k', 'l',
       'm', 'n', 'o', 'p', 'q', 'r',
       's', 't', 'u', 'v', 'w', 'x',
       'y', 'z', '1', '2', '3', '4',
       '5', '6', '7', '8', '9', '0']

# تابع برای کرک کردن رمز عبور
def crack_password(user_password):
    attempts = 0
    ps = ''
    while ps != user_password:
        ps = ''
        for letter in range(len(user_password)):
            # انتخاب تصادفی یک کاراکتر از لیست
            guess = pas[randint(0, len(pas) - 1)]
            ps += guess
        attempts += 1
        print(f"Attempt {attempts}: {ps}", end='\r')  # نمایش پیشرفت
    return ps, attempts

# شروع فرآیند کرک کردن
print("\nCracking password...")
cracked_password, total_attempts = crack_password(u_pass)

# نمایش نتیجه
print(f"\nYour password is: {cracked_password}")
print(f"Total attempts: {total_attempts}")