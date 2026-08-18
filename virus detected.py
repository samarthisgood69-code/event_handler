from tkinter import *
from tkinter import messagebox
root=Tk()
root.geometry("260x260")
def tri():
    messagebox.showwarning("Stop!There is some virus detected")
button=Button(root, text="Scan for virus",command=tri)
button.place(x=50, y=100)
root.mainloop()
