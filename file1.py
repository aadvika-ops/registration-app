import tkinter as tk
root=tk.Tk()
root.config(bg="#bdd6b7")
root.title("REGISTRATION APP")
root.geometry("750x650")


button1=tk.Button(root,text="SUBMIT",bg="#d6b7ca",fg="#000000",font=("Calibre",15,"bold","italic"))
button1.place(x=310,y=500)

label1=tk.Label(root,text="Name",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label1.place(x=60,y=100)
label2=tk.Label(root,text="COURSE",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label2.place(x=60,y=150)
label3=tk.Label(root,text="SEMESTER",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label3.place(x=60,y=200)
label4=tk.Label(root,text="FORM NUMBER",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label4.place(x=60,y=250)
label5=tk.Label(root,text="CONTACT NUMBER",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label5.place(x=60,y=300)
label6=tk.Label(root,text="EMAIL ID",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label6.place(x=60,y=350)
label7=tk.Label(root,text="ADDRESS",bg="#bdd6b7",fg="black", font=("Arial",20,"bold"))
label7.place(x=60,y=400)

label8=tk.Label(root,text="FORM",bg="#bdd6b7",fg="black", font=("Arial",20,"bold","underline"))
label8.place(x=310,y=20)

entry1=tk.Entry(root,font=("Arial",25,"italic"))
entry1.place(x=150,y=100)

entry2=tk.Entry(root,font=("Arial",25,"italic"))
entry2.place(x=180,y=150)

entry3=tk.Entry(root,font=("Arial",25,"italic"))
entry3.place(x=220,y=200)

entry4=tk.Entry(root,font=("Arial",25,"italic"))
entry4.place(x=280,y=250)

entry5=tk.Entry(root,font=("Arial",25,"italic"))
entry5.place(x=340,y=300)

entry6=tk.Entry(root,font=("Arial",25,"italic"))
entry6.place(x=190,y=350)

entry7=tk.Entry(root,font=("Arial",25,"italic"))
entry7.place(x=200,y=400)
tk.mainloop()