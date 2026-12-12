import tkinter as tk

class PageOne(tk.Frame):  # ارث‌برداری از Frame برای ایجاد یک صفحه
    def __init__(self, parent):
        super().__init__(parent)
        
        label = tk.Label(self, text="این صفحه اول است.", font=("Arial", 16))
        label.pack(pady=20)

        button = tk.Button(self, text="رفتن به صفحه دوم", command=lambda: parent.show_page(PageTwo))
        button.pack(pady=10)

class PageTwo(tk.Frame):  # ارث‌برداری از Frame برای ایجاد صفحه دوم
    def __init__(self, parent):
        super().__init__(parent)
        
        label = tk.Label(self, text="این صفحه دوم است.", font=("Arial", 16))
        label.pack(pady=20)

        button = tk.Button(self, text="رفتن به صفحه اول", command=lambda: parent.show_page(PageOne))
        button.pack(pady=10)

class MainApp(tk.Tk):  # کلاس اصلی برای مدیریت صفحات
    def __init__(self):
        super().__init__()
        self.title("مدیریت صفحات")
        self.geometry("400x300")

        # ذخیره صفحات
        self.pages = {}
        for PageClass in (PageOne, PageTwo):
            page = PageClass(self)
            self.pages[PageClass] = page
            page.grid(row=0, column=0, sticky="nsew")  # قرار دادن تمام صفحات در یک موقعیت

        self.show_page(PageOne)  # نمایش صفحه اول به عنوان پیش‌فرض

    def show_page(self, page_class):
        page = self.pages[page_class]
        page.tkraise()  # بالا بردن صفحه مورد نظر

# ایجاد نمونه از کلاس اصلی و اجرا
if __name__ == "__main__":
    app = MainApp()
    app.mainloop()