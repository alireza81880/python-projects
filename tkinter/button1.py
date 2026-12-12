from tkinter import *

def print_l():
    print("hello word")
    b.config(text='s')
window=Tk()
window.title("icc")
Button(window,text="click me",command=print_l).pack()
b=Label(window,text="")
b.pack()

window.geometry("400x400")
window.mainloop()