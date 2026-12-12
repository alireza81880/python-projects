import matplotlib.pyplot as plt 
from tkinter import *
import random
x = [1,2,3,4,5,6] 
y = [2,4,1,5,2,6] 
def pl1():
    x.append(random.randint(0,10))
    y.append(random.randint(0,15))
    plt.plot(x, y, color='green,', linestyle='dashed', linewidth = 3, 
		marker='o', markerfacecolor='blue', markersize=12) 
    plt.ylim(1,8) 
    plt.xlim(1,8) 
    plt.xlabel('x - axis') 
    plt.ylabel('y - axis') 
    plt.title('Some cool customizations!') 
    plt.show()


counter=0
#seda zdn tabl bd az click
def print_l():
    global counter
    counter+=1
    print(counter)
    hello_cnt.config(text="count: {}".format(counter))
window=Tk()
window.title("3")
hello_cnt=Label(window,text="tabel: ")
hello_cnt.pack()

Button(window,text="real time: ",command=pl1).pack()

window.geometry("400x400")
window.mainloop()