from tkinter import *
from tkinter.ttk import Combobox

def gentab():
    x1 = x.get()
    rangeN = Ropts.get()
    tables = ""
    for i in range(rangeN+1):
        tables+=str(x1)+"x"+str(i)+"="+str(x1*i)+"\n"
    table.config(text=tables)

root = Tk()
root.config(background="orange")
root.title("math table")

mtL = Label(root,text="Maths Table generater", font=("Arial",30),bg="orange",fg="white")
mtL.grid(row=0,column=0)

select = Label(root,text="select your number and range", font=("Arial",15),bg="white",fg="orange")
select.grid(row=1,column=0)

x = IntVar()
num = Combobox(root,textvariable=x,width=3)
num.grid(row=2,column=0)

num["values"]=tuple(range(1,101))

Ropts = IntVar()
r1 = Radiobutton(root,text="10",variable=Ropts,value=10)
r1.grid(row=3,column=0)
r2 = Radiobutton(root,text="20",variable=Ropts,value=20)
r2.grid(row=4,column=0)
r3 = Radiobutton(root,text="30",variable=Ropts,value=30)
r3.grid(row=5,column=0)

gen = Button(root, text="GENERATE",font=("Arial",15),bg="blue",fg="white",command=gentab)
gen.grid(row=6, column=0)

table = Label(root,text = "-",font=("Arial",10),bg="white",fg="blue")
table.grid(row=7,column=0)

root.mainloop()