from tkinter import *

root = Tk()
root.title("oogle")
root.geometry("400x600")

frame = Frame(master=root,height=100, width=200, bg="lightblue")

lbl1 = Label(frame,text="FULL NAME",bg="lightblue",fg="black",width=20)
lbl2 = Label(frame,text="EMAIL",bg="lightblue",fg="black",width=20)
lbl3 = Label(frame,text="PASSWORD",bg="lightblue",fg="black",width=20)

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame,show="*")

def display():
    name = name_entry.get()
    greet = "Hello " + name
    message = "\n Welcome to Oogle , congrats on creating your account"
    textbox.insert(END,greet + message)

textbox = Text(bg = "lightblue", fg = "white",)    

btn = Button(frame,text="SUBMIT",bg="blue",fg="white",command=display)

