from tkinter import *

def p():
    print("hello")
window=Tk()
window.title("meno")

menubar=Menu(window)
option=Menu(menubar,tearoff=0)
option.add_command(label="open")
option.add_command(label="save")
option.add_command(label="exit",command=window.quit)
menubar.add_cascade(label="option",menu=option)
window.config(menu=menubar)
window.geometry("300x300")
window.mainloop()