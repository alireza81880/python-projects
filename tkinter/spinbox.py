from tkinter import *

def get_v():
    print(spin.get())
window=Tk()
window.title("ic")
spin=Spinbox(window,from_=0,to=100)
spin.pack()

Button(window,text="get_value",command=get_v).pack()
window.geometry("400x400")
window.mainloop()