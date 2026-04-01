from tkinter import *

root = Tk()
root.title("Main")
root.geometry("400x300")

def TopWin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("TopLevel Window")

    l2 = Label(top, text="This is a top level window")
    l2.pack()

    top.mainloop()

l = Label(root, text="This is root window")
btn = Button(root, text="Click here to create another window", command= lambda : TopWin())

l.pack()
btn.pack()

root.mainloop()