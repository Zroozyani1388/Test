#معرفي مازول هاي مورد استفاده
from collections import*
from tkinter import*
from tkinter.ttk import*
from tkinter import messagebox
from PIL import*
w = Tk()#معرفيtkinter 
w.geometry('600x400')#ويزگي هاي ظاهري
w.title('دفترچه تلفن')
w.config(bg='lightgreen')
w.config(cursor=' hand2')
## exchange , hand1 , hand2 ,dot,... شکل هاي نشانگر که ميشه جلوي cursorگذاشت
#w.withdraw()          مخفي کردن پنجره
icon=PhotoImage(file='icon.png')
w.iconphoto(True,icon)

#####توابع#####
#تابع سيو کاربر جديد
def add():
    contact=Contact(n_fname.get(),n_lname.get(),n_mobal.get())
    contacts.append(contact)
    show(tree,contact)
    z.destroy()
    messagebox.showinfo('افزودن مخاطب',' :) مخاطب شما با موفقيت افزوده شد ')#پيامي که به کاربر نمايش داده ميشه
def showmessage(event):
     w.config(cursor='exchange')
# واسه فريم 3تابع اضافه کردن
def show_add_form():
    global z
    z= Tk()
    #فريم ها 
    left_f=Frame(z)#به معناي فريم(f)
    left_f.pack(side=TOP)
    right_f=Frame(z)
    right_f.pack(side=TOP)
    fname_f=Frame(left_f)
    fname_f.pack(side=TOP)
    lname_f=Frame(left_f)
    lname_f.pack(side=TOP)
    mobile_f=Frame(left_f)
    mobile_f.pack(side=TOP)

    global n_fname
    global n_lname
    global n_mobal
    n_fname=StringVar(fname_f)
    n_lname=StringVar(fname_f)
    n_mobal=StringVar(fname_f)
    
    a=Label(fname_f,text="اسم")
    a.pack(side=TOP)
    a1=Entry(fname_f,textvariable=n_fname)
    a1.pack(side=TOP)
    a2=Label(lname_f,text="فاميل")
    a2.pack(side=TOP)
    a3=Entry(lname_f,textvariable=n_lname)
    a3.pack(side=TOP)
    a4=Label(mobile_f,text="شماره")
    a4.pack(side=TOP)
    a5=Entry(mobile_f,textvariable=n_mobal)
    a5.pack(side=TOP)
    #
    a6=Button(right_f,text="افزودن",command=add)
    a6.bind('<Button>', showmessage)
    a6.pack()
    w.mainloop()
def show(tree,contacts):
##    for contact in contacts:
    tree.insert('',END,values=(n_fname.get(),n_lname.get(),n_mobal.get()))
#تابع جستجو
def filter_contacts():
    global result
    result=[]
    global b
    b=s.get()
    for contact in contacts:
        if b in contact.fname or b in contact.lname:
            result.append(contact)
    x = tree.get_children()
    for contact in x: ## Changing all children from root item
  #      tree.item(item, text="blub", values=("foo", "bar"))
        tree.delete(contact)
    '''for i in range (len(contacts)):
        if i<9:
            a='I00'+str(i+1)
            c=(a,)
            tree.delete(c)
            c=()
        if i>9:
            e='I0'+str(i+1)
            d=(e,)
            tree.delete(d)
            d=()'''
    for i in range(len(result)):
        tree.insert('',END,values=result[i])
    return result
#تابع دکمه نمایش همه

def all():

    x = tree.get_children()
    for item in x: ## Changing all children from root item
  #      tree.item(item, text="blub", values=("foo", "bar"))
        tree.delete(item)
    for i in range(len(contacts)):
        tree.insert('',END,values=contacts[i])
'''
    for i in range (len(result)):
        if i<9:
            a='I00'+str(i+1)
            c=(a,)
            delit=tree.selection()#انتخاب کردن
            print(delit)
            tree.delete(c)
            c=()
        if i>9:
            e='I0'+str(i+1)
            d=(e,)
            tree.delete(d)
            d=()'''
#تابع حذف
def dilite():
    messagebox.showwarning('حذف','آيا از حذف مخاطب اطمينان داريد ؟')
    delit=tree.selection()#انتخاب کردن
    tree.delete(delit)
#تابع اضافه کردن مقدار هاي جديدي که کاربر در اديت داده
def edit_add():
    contact=Contact(ol_fname.get(),ol_lname.get(),ol_mobal.get())
    contacts[c]=contact
    tree.insert('',[c],values=(ol_fname.get(),ol_lname.get(),ol_mobal.get()))
    tree.delete(a_edit)
    ed.destroy()
    messagebox.showinfo('افزودن مخاطب',' :) مخاطب شما با موفقيت ويرايش شد ')#پيامي که به کاربر نمايش داده ميشه
#تابع اديت
def edit():
    global a_edit
    a_edit=tree.selection()
    print(a_edit)
    global b
    b=a_edit[0]
    global c
    c=int(b[3])-1
    global ed
    ed=Tk()
    lf=Frame(ed)
    lf.pack(side=TOP)
    rf=Frame(ed)
    rf.pack(side=TOP)
    fnf=Frame(lf)
    fnf.pack(side=TOP)
    lnf=Frame(lf)
    lnf.pack(side=TOP)
    mf=Frame(lf)
    mf.pack(side=TOP)
    
    global ol_fname
    global ol_lname
    global ol_mobal
    o_fname=contacts[c].fname
    o_lname=contacts[c].lname
    o_mobal=contacts[c].mobile
    ol_fname=StringVar(ed)
    ol_lname=StringVar(ed)
    ol_mobal=StringVar(ed)
    ol_fname.set(o_fname)
    ol_lname.set(o_lname)
    ol_mobal.set(o_mobal)
   
    a=Label(fnf,text="اسم")
    a.pack(side=TOP)
    a1=Entry(fnf,textvariable=ol_fname)
    a1.pack(side=TOP)
    a2=Label(fnf,text="فاميل")
    a2.pack(side=TOP)
    a3=Entry(fnf,textvariable=ol_lname)
    a3.pack(side=TOP)
    a4=Label(fnf,text="شماره")
    a4.pack(side=TOP)
    a5=Entry(fnf,textvariable=ol_mobal)
    a5.pack(side=TOP)
    a6=Button(rf,text="اديت",command=edit_add)
    a6.pack()
    w.mainloop()
#تابع نوشتن اعضا
def save():
    f=open('contacts.txt','w')
    f.write(str(contacts))
    f.close()
# تابع خواندن اعضا
#فريم 1(جستجو)
search = Frame(w)
search.pack(side = TOP)
s=StringVar(search)
s1=Entry(search,textvariable=s)
s1.pack(side = LEFT)
s2=Button(search,text="search",command=filter_contacts)
s2.pack(side=LEFT)
s3=Button(search,text="همه مخاطبین",command=all)
s3.pack(side=LEFT)
s4=Button(search,text="بستن برنامه",command=save)
s4.pack(side=LEFT)
#فريم2(مخاطبين)
liste = Frame(w)
liste.pack(side=TOP)
tree=Treeview(liste,columns=('first_name','last_name','phone'))
tree.column('#0',width=0)
tree.heading('first_name',text='First Name')
tree.heading('last_name',text='Last name')
tree.heading('phone',text='phone')
Contact=namedtuple("Contact","fname lname mobile")
contacts = []
tree.pack()
#فريم3
addition=Frame(w)
addition.pack(side=TOP)
a1=Button(addition,text="addition",command=show_add_form)
a1.pack(side=LEFT)
a2=Button(addition,text="Delete",command=dilite)
a2.pack(side=LEFT)
a3=Button(addition,text="Edit",command=edit)
a3.pack(side=LEFT)
img=Image.open('E:\python\دفترچه تلفن\icon.jpg')
img=ImageTk.PhotoImage(img)

a4=Button(addition,text="",image=img)
a4.pack(side=LEFT)
#ايجاد  فريم (ويجت)
left_frame =Frame(w)
w.mainloop()
