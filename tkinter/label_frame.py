from tkinter import *
window=Tk()
frame=LabelFrame(window)
frame.pack(fill="both",expand=True)

frame1=Frame(window,bg="white")
frame1.pack(fill="both",expand=True)
frame2=Frame(window,bg="green")
frame2.pack(fill="both",expand=True)
Label(frame,text="label in ").pack()
window.geometry("400x400")
window.mainloop()