from tkinter import *
def get_v():
    scale_var=scale_dim.get()
    if scale_var>100:
        print("higher than a hunderd")
    else:
        print("lower than a hunderd")
Window=Tk()
scale_dim=Scale(Window,from_=0,to=200,resolution=0.1,orient=HORIZONTAL)
scale_dim.pack()
Button(Window,text="get value",command=get_v).pack()
Window.geometry("400x400")
Window.mainloop()