#digital clock
from tkinter import *
from time import strftime

root = Tk()
root.title("Digital Clock")

time_label = Label(root, font = ('calibri',40,'bold'),background = 'orange',foreground = 'white')
time_label.pack(anchor = 'center')

def Time():
    wn = strftime('%H:%M:%S %p')
    time_label.config(text=wn)
    time_label.after(1000,Time)

Time()











root.mainloop()
