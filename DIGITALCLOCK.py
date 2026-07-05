# first we have to import tkinter module in python (this module is used for graphical interface in the python)
#GUI= gui refer to we are design our program in best way 

import tkinter as  tk 
from time import strftime

#strftime is used for import the current date and time in the python 

root = tk.Tk() # we are creating an object from tk
root.title("Digital clock")

def time():
    string = strftime("%H:%M:%S:%p \n %D")
    label.config(text = string )
    label.after(1000,time)

label = tk.Label(root, font = ('calibri', 50,'bold'), background = 'yellow', foreground = 'black')
label.pack(anchor='center')


time()

root.mainloop()
