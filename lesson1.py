from tkinter import *

root=Tk()
root.title("System login")

root.geometry("300x180")

Label(root,text="Username").grid(row=0,column=0,padx=10,pady=10)
Label(root,text="Password").grid(row=1,column=0,padx=10,pady=10)

username_Entry=Entry(root,width=20)
username_Entry.grid(row=0,column=1,padx=10,pady=10)
password_Entry=Entry(root,width=20,show="*")
password_Entry.grid(row=1,column=1,padx=10,pady=10)
def login():
    username=username_Entry.get()
    password=password_Entry.get()
    print("Username:",username)
    print("Password:",password)

def cancel():
    root.destroy()
login_button=Button(root,text="Login",bg="green",fg="white",width=10,command=login)
login_button.grid(row=2,column=0,padx=10,pady=20)
cancel_button=Button(root,text="Cancel",bg="red",fg="white",width=10,command=cancel)
cancel_button.grid(row=2,column=1,padx=10,pady=20)
root.mainloop()