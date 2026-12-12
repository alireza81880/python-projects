from tkinter import *

def get_s():
    print("check button state:  ",male_var.get())
    if male_var.get()==1:
        btn1.config(text="سلام چطوری")
    else:
        btn1.config(text="do regular mode")
       
Window=Tk()
Window.title("check")
male_var =IntVar()
Checkbutton(Window,text="male",variable=male_var).pack()
Button(Window,text="show state",command=get_s).pack()
btn1=Label(Window,text="")
btn1.pack()
Window.geometry("400x400")
Window.mainloop()