from tkinter import *

# creating a window
wndw = Tk()
wndw.geometry ('200x200')

btn = Button(wndw, text="Close Tab", bg = "black", fg = "red", command = wndw.destroy)
btn.pack()
wndw.mainloop()


