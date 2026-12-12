from tkinter import *
from tkinter import *
Window=Tk()

Modes={("male","male"),("femele","female"),("not to mention","none")}
choice=StringVar()
choice.set("male")

for text,mode in Modes:
    Radiobutton(Window,text=text,variable=choice,value=mode).pack()


Window.geometry("400x400")
Window.mainloop()