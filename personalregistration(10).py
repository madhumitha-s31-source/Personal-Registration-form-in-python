from tkinter import *
#rom PIL import,IamgeTk
from tkinter import messagebox
import mysql.connector

#windows size
windows = Tk()
windows.title("personal registration form")
windows.geometry("540x640")
windows.resizable(0,0)

#database section
def submit():
    if firstnameEntry.get()=="":
        messagebox.showeerror("alert!","please enter your first name")

    elif lastnameEntry.get()=="":
        messagebox.showerror("alert!","please enter your last name")

    elif emailEntry.get()=="":
        messagebox.showerror("alert!","please enter your email")

    elif genderEntry.get()=="":
        messagebox.showerror("alert!","please enter your gender")

    elif phonenumberEntry.get()=="":
        messagebox.showerror("alert!","please enter your phone number")

    elif usernameEntry.get()=="":
        messagebox.showerror("alert!","please enter your username")

    elif passwordEntry.get()=="":
        messagebox.showerror("alert!","please enter your password")

    elif confirmpasswordEntry.get()=="":
        messagebox.showerror("alert!","please  confirm your password")

    elif passwordEntry.get()!= confirmpasswordEntry.get():
        messagebox.showerror("alert!","passwords do not match")

    else:
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="saranya@3",database="registration_form")
        mycursor=mydb.cursor()
        #mycursor.execute("create database personal_registration_form")
        #mycursor.execute("use personal_registration_form")
        
        
        messagebox.showinfo("success","sucessful connection")
        print("worked")

        messagebox.showinfo("sucess","table created sucessfully")
         
    
        firstname=firstnameEntry.get()
        lastname=lastnameEntry.get()
        email=emailEntry.get()
        gender=genderEntry.get()
        phone_number=phonenumberEntry.get()                                                                                        
        username=usernameEntry.get()
        password=passwordEntry.get()
        confirmpassword=confirmpasswordEntry.get()
        mycursor.execute("insert into p_details values('%s','%s','%s','%s','%s','%s','%s','%s')"%(firstname,lastname,email,gender,phone_number,username,password,confirmpassword))
        mydb.commit()
        mydb.close()
        messagebox.showinfo("sucess","table inserted sucessfully")

def show1():
    passwordEntry.configure(show="#")
    check1.configure(command=hide1)

def hide1():
    passwordEntry.configure(show="")
    check1.configure(command=show1)

def show2():
    confirmpasswordEntry.configure(show="#")
    check2.configure(command=hide2)

def hide2():
    confirmpasswordEntry.configure(show="")
    check2.configure(command=show2)
    
#section for getting data from the entry fields
firstname=StringVar()
lastname=StringVar()
email=StringVar()
gender=StringVar()
phone_number=IntVar()
username=StringVar()
password=StringVar()
confirmpassword=StringVar()

#frame
frame = Frame(windows,width=610,height=640,bg="black",bd=8)
frame.place(x=0,y=0)


#labels and entry fields
heading=Label(frame,text="personal registration form",fg="#97ffff",font=("calibre",20,"bold"))
heading.place(x=90,y=3)

firstnamelbl=Label(frame,text="first name:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
firstnamelbl.place(x=10,y=70)

firstnameEntry=Entry(frame,width=30,borderwidth=2)
firstnameEntry.place(x=240,y=70)

lastnamelbl=Label(frame,text="last name:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
lastnamelbl.place(x=10,y=110)

lastnameEntry=Entry(frame,width=30,borderwidth=2)
lastnameEntry.place(x=240,y=110)

emaillbl=Label(frame,text="Email:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
emaillbl.place(x=10,y=150)

emailEntry=Entry(frame,width=30,borderwidth=2)
emailEntry.place(x=240,y=150)

genderlbl=Label(frame,text="gender:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
genderlbl.place(x=10,y=210)

genderEntry=Entry(frame,width=30,borderwidth=2)
genderEntry.place(x=240,y=210)

phonenumberlbl=Label(frame,text="phone number:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
phonenumberlbl.place(x=10,y=260)

phonenumberEntry=Entry(frame,width=30,borderwidth=2)
phonenumberEntry.place(x=240,y=260)

usernamelbl=Label(frame,text="username:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
usernamelbl.place(x=10,y=300)

usernameEntry=Entry(frame,width=30,borderwidth=2)
usernameEntry.place(x=240,y=300)

passwordlbl=Label(frame,text="password:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
passwordlbl.place(x=10,y=350)

passwordEntry=Entry(frame,width=30,borderwidth=2)
passwordEntry.place(x=240,y=350)

confirmpasswordlbl=Label(frame,text="confirmpassword:",fg="#97ffff",bg="black",font=("calibre",15,"bold"))
confirmpasswordlbl.place(x=10,y=400)

confirmpasswordEntry=Entry(frame,width=30,borderwidth=2)
confirmpasswordEntry.place(x=240,y=400)


submitbtn=Button(frame,text="submit",width=15,borderwidth=5,height=2,bg="#7f7fff",fg="white",cursor="hand2",border=2,font=("#57a1f8",16,"bold"),command=submit)
submitbtn.place(x=150,y=500)

bckbtn=Button(frame,text="<<",width=10,border=2,height=2,cursor="hand2",bg="black",fg="white")
bckbtn.place(x=0,y=550)

#checkbuttons
check1=Checkbutton(frame,text="",bg="black",command=show1)
check1.place(x=420,y=350)

check2=Checkbutton(frame,text="",bg="black",command=show2)
check2.place(x=420,y=400)

windows.mainloop()
