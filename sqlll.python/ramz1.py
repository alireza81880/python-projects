import subprocess
import re

def get_wifi_password(ssid):
    try:
        # نمایش جزئیات پروفایل وای‌فای
        result = subprocess.run(
            ["netsh", "wlan", "show", "profile", f"name={ssid}", "key=clear"],
            capture_output=True,
            text=True
        )

        if "Profile" not in result.stdout:
            return "شبکه مورد نظر پیدا نشد."

        # استفاده از Regular Expression برای پیدا کردن رمز
        match = re.search(r"Key Content\s*:\s*(.*)", result.stdout)
        if match:
            password = match.group(1).strip()
            return f"رمز شبکه {ssid}: {password}"
        else:
            return "رمز برای این شبکه یافت نشد."
    
    except Exception as e:
        return f"خطا: {e}"

# تابع اصلی
def main():
    ssid = input("نام شبکه (SSID) را وارد کنید: ")
    password = get_wifi_password(ssid)
    print(password)

if __name__ == "__main__":
    main()