from tkinter import *

def add_name():
    list_box.insert(END,name.get())
Window=Tk()
def delete_list():
    list_box.delete(0,END)
name=Entry(Window)
name.pack()
Button(Window,text="add name",command=add_name).pack()
Button(Window,text="clear",command=delete_list).pack()
list_box=Listbox(Window)
list_box.pack()

Window.geometry("400x400")
Window.mainloop()