import matplotlib.pyplot as plt
from tkinter import *

def change_s():
    s_l.config(text="status: online",fg="green")
window=Tk()
window.title("widget ")


s_l=Label(window,text="status: offline",fg="red")
s_l.pack()
Button(window,text="click em",width=15,bd=10,command=change_s).pack()
window.geometry("400x400")
window.mainloop()