from tkinter import *
window=Tk()
window.title("c")
c_w=Canvas(window,width=500,height=320)
c_w.pack()
c_w.create_line(50,20,10,100,fill="red",dash=(4,4))
c_w.create_rectangle(100,20,200,100,fill="yellow")
window.mainloop()