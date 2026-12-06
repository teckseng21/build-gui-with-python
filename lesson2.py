from tkinter import *

from numpy import save

root = Tk()
root.title("Book inventory")

root.geometry("640x411")

Label(root, text="Book Title").place(x=170, y=120)
Label(root, text="Author").place(x=170, y=140)
Label(root, text="Price").place(x=170, y=160)

Title_Entry=Entry(root,width=40)
Author_Entry=Entry(root,width=40)
Price_Entry=Entry(root,width=40)

Title_Entry.place(x=250, y=120)
Author_Entry.place(x=250, y=140)
Price_Entry.place(x=250, y=160)

save_button=Button(root,text="Save",bg="green",fg="white",width=20,command=None)
save_button.place(x=270, y=200 )

root.mainloop()