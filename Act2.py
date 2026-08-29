from tkinter import *

wndw = Tk()
wndw.geometry("500x600")
wndw.title("Account creation")

us1 = Label (wndw, text="Username:").place(x=40, y=100)
psw1 = Label (wndw, text="Password:").place(x=40, y=200)

User_entry= Entry(wndw, width= 30 ).place(x=110, y=100)
Pass_entry= Entry(wndw, width= 30).place(x=110, y=200)

submit_entry= Button(wndw, text="Submit").place(x=75, y=300)

wndw.mainloop()