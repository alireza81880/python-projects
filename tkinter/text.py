from tkinter import *
def save():
   #print(t.get(1.0,END))
   with open("output1.txt","w") as f:
      f.write(t.get(1.0,END))
def load():
    with open("output1.txt") as f:
       data=f.read()
       t.insert(INSERT,data)
Window=Tk()

t=Text(Window)
t.pack()
Button(Window,text="save",command=save).pack()
Button(Window,text="open",command=load).pack()


Window.geometry("400x400")
Window.mainloop()