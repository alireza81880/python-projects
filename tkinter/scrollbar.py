
from tkinter import *

window=Tk()

scrollbar=Scrollbar(window)
scrollbar.pack(side=RIGHT,fill=BOTH)
list_box=Listbox(window)

list_box.pack(expand=True,fill=BOTH)
for line in range(200):
    list_box.insert(END,"this is line number {}".format(line))

scrollbar.config(command=list_box.yview)
Button(window,text="click em",width=15,bd=10).pack()
window.geometry("400x400")
window.mainloop()