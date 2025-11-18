from tkinter import *
from tkinter import ttk
from client import Client
from tkinter import messagebox,simpledialog
#debut tkinter
root = Tk()
# title
root.title("Gestion client")
# geometry(widthxheight)
root.geometry('1250x700')
##les fonctions
Clients=[]
def charger(Clients):
    ClearRows()
    for client in Clients:
        table.insert("", "end", values=(client.getNumero(),client.getNom(),client.getPays(),client.getCa()))
    totalCA(Clients)
def chargerParPays(pays):
    ClientsFiltrer=[]
    for client in Clients:
        if pays==client.getPays():
                ClientsFiltrer.append(client)
    charger(ClientsFiltrer)
def ClearRows():
    for item in table.get_children():
            table.delete(item)
def add():
    num=num_input.get().strip()
    nom=nom_input.get().strip()
    pays=pays_var.get().strip()
    chiffreAffaire=chiffre_input.get().strip()
    if(num!="" and nom!="" and pays!="" and chiffreAffaire!="" and num.isnumeric()) and chiffreAffaire.isnumeric():
        for client in Clients:
            if client.getNom()==nom or client.getNumero()==num:
                messagebox.showwarning("Erreur", "cette client déja ajouter")
                return
        Clients.append(Client(num,nom,pays,chiffreAffaire))
        charger(Clients)
    else:
        messagebox.showwarning("error informations","saisir des informations correctes")
def find():
    num=simpledialog.askinteger("find","donner le numéro de client")
    if num is None:
        return
    ClientsFiltrer=[client for client in Clients if int(num)==int(client.getNumero())]
    if ClientsFiltrer==[]:
        messagebox.showwarning("Introuvable","client n'est pas trouvé")
        return
    client=ClientsFiltrer[0]
    numero.set(client.getNumero())
    nom.set(client.getNom())
    pays_var.set(client.getPays())
    chiffre.set(client.getCa())
    bto_update.config(state=ACTIVE)
    bto_delete.config(state=ACTIVE)
    bto_add.config(state=DISABLED)
    num_input.config(state=DISABLED)
    bto_clear.config(state=DISABLED)
def clear():
    numero.set(0)
    nom.set("")
    pays_var.set("Maroc")
    chiffre.set(0.0)
def delete():
    choix=messagebox.askyesno("Confirmation","est ce que tu dois supprimer ?")
    if choix :
        ele=list(filter(lambda num:str(num.getNumero())==str(numero.get()),Clients))[0]
        del Clients[Clients.index(ele)]
        clear()
        charger(Clients)
        bto_delete.config(state=DISABLED)
        bto_update.config(state=DISABLED)
        bto_add.config(state=ACTIVE)
        num_input.config(state=ACTIVE)
        bto_clear.config(state=ACTIVE)
def update():
    choix=messagebox.askyesno("Confirmation","est ce que tu dois modifier ?")
    if choix:
        ele = list(filter(lambda num: str(num.getNumero()) == str(numero.get()), Clients))[0]
        ele.setNumero(numero.get())
        ele.setNom(nom.get())
        ele.setPays(pays_var.get())
        ele.setCa(chiffre.get())
        clear()
        charger(Clients)
        bto_delete.config(state=DISABLED)
        bto_update.config(state=DISABLED)
        bto_add.config(state=ACTIVE)
        num_input.config(state=ACTIVE)
        bto_clear.config(state=ACTIVE)
def exit():
    res=messagebox.askokcancel("Confirmation","est ce que tu dois quitter ?")
    if res:
        file = open("clients.txt", "w+")
        for client in Clients:
            if Clients.index(client)==len(Clients)-1:
                file.write(str(
                    client.getNumero()) + ";" + client.getNom() + ";" + client.getPays() + ";" + str(
                    client.getCa()))
            else:
                file.write(str(
                    client.getNumero()) + ";" + client.getNom() + ";" + client.getPays() + ";" + str(
                    client.getCa()) + "\n")
        file.close()
        root.destroy()
def ChargeAuto():
    try:
        file = open("clients.txt", "r", encoding="utf-8")
        content = file.read()
        if content!="":
            rows = content.split("\n")
            for row in rows:
                r = row.split(";")
                Clients.append(Client(r[0], r[1], r[2], r[3]))
    finally:
        file.close()
    charger(Clients)
def totalCA(Clients):
    if Clients!=[]:
        res = sum([float(c.getCa()) for c in Clients])
        totalVar.set(res)
root.protocol("WM_DELETE_WINDOW",exit)

#style
style=ttk.Style()
style.theme_use("vista")

#style button
style.configure("TButton",
                font=("Helvetica", 8),
                foreground="black",
                background="#007acc",
                padding=4)
#style input
style.configure("TEntry",
                padding=5,
                relief="solid",
                borderwidth=5,
                
                )
#style lable
style.configure("TLabel",
                font=("System", 10),
                foreground="#333")
#style table
style.configure("Treeview",
                background="#f0f0f0",
                foreground="black",
                rowheight=25,
                fieldbackground="#f0f0f0",
                font=("Helvetica", 10))

style.configure("Treeview.Heading",
                background="#007acc",
                foreground="#007acc",
                font=("Helvetica", 10, "bold"))
#style combobox
style.configure("TCombobox",
                padding=5,
                font=("Helvetica", 10))
#style radio
style.configure("TRadiobutton",
                font=("Helvetica", 11),
                foreground="black",
                background="#f0f0f0",
                padding=10)


#label
num_label=ttk.Label(root, text='Numéro client :')
nom_label=ttk.Label(root, text='Nom client :')
pays_label=ttk.Label(root,text='pays :')
chiffre_label=ttk.Label(root,text='Chiffre affaire :')
pays_radio_label=ttk.Label(root,text='pays :',border=10,relief="solid",width=30,padding=4,anchor="center")
total=ttk.Label(root,text="total : ")

#input
numero=IntVar()
num_input=ttk.Entry(root,textvariable=numero,width=25)
nom=StringVar()
nom_input=ttk.Entry(root,textvariable=nom,width=25)
chiffre=DoubleVar()
chiffre_input=ttk.Entry(root,textvariable=chiffre,width=25)
totalVar=DoubleVar()
total_input=ttk.Entry(root,foreground="black",textvariable=totalVar,state=DISABLED,width=25)
#combobox
pays_var=StringVar()
pays_combo=ttk.Combobox(root,textvariable=pays_var,state="readonly",width=23)
pays_combo['values']=("Maroc","France","autre")
pays_combo.current(0)
#button
bto_add=ttk.Button(root,text='Add',width=17,command=add)
bto_find=ttk.Button(root,text='Find',width=17,command=find)
bto_delete=ttk.Button(root,text='Delete',width=17,state=DISABLED,command=delete)
bto_update=ttk.Button(root,text='Update',width=17,state=DISABLED,command=update)
bto_clear=ttk.Button(root,text='Clear',width=17,command=clear)
bro_exit=ttk.Button(root,text='Exit',width=17,command=exit)

#table
table=ttk.Treeview(root,columns=("nombre","nom","pays","ca"),show="headings")
table.heading("nombre",text="Nombre client",anchor="center")
table.heading("nom",text="Nom client",anchor="center")
table.heading("pays",text="Pays",anchor="center")
table.heading("ca",text="Ca",anchor="center")
#colum width
table.column("nombre",width=230,anchor="center")
table.column("nom",width=230,anchor="center")
table.column("pays",width=230,anchor="center")
table.column("ca",width=230,anchor="center")

#add

###################################
table.pack(padx=10,pady=10)
#chargement de fichier text
ChargeAuto()
#affichage de total
totalCA(Clients)
#radio
choix_pays = StringVar()
choix_pays.set("tous")
radio1 =ttk.Radiobutton(root, text="Tous",variable=choix_pays, value="tous",command=lambda:charger(Clients))
radio2 =ttk.Radiobutton(root, text="Maroc", variable=choix_pays, value="maroc",command=lambda:chargerParPays("Maroc"))
radio3 =ttk.Radiobutton(root, text="France", variable=choix_pays, value="france",command=lambda:chargerParPays("France"))
radio4 =ttk.Radiobutton(root, text="Autre", variable=choix_pays, value="autre",command=lambda:chargerParPays("autre"))

#spadding
bto_add.pack(pady=5)
bto_clear.pack(pady=5)
bto_delete.pack(pady=5)
bto_find.pack(pady=5)
bto_update.pack(pady=5)
num_input.pack(pady=5)
nom_input.pack(pady=5)
chiffre_input.pack(pady=5)
num_label.pack()
nom_label.pack()
chiffre_label.pack()
pays_label.pack()
pays_radio_label.pack(pady=5)
table.pack(pady=10)
pays_combo.pack(pady=5)



#place
num_label.place(x=10,y=14)
nom_label.place(x=10,y=64)
pays_label.place(x=10,y=114)
chiffre_label.place(x=10,y=164)
num_input.place(x=120,y=10)
nom_input.place(x=120,y=60)
pays_combo.place(x=120,y=110)
chiffre_input.place(x=120,y=160)
total.place(x=620,y=604)
total_input.place(x=680,y=600)
bto_add.place(x=30,y=250)
bto_find.place(x=165,y=250)
bto_delete.place(x=30,y=290)
bto_update.place(x=165,y=290)
bto_clear.place(x=30,y=330)
bro_exit.place(x=165,y=330)
table.place(x=320,y=10)
pays_radio_label.place(x=30,y=420)
radio1.place(x=40,y=450)
radio2.place(x=40,y=480)
radio3.place(x=40,y=510)
radio4.place(x=40,y=540)


# fin Tkinter
root.mainloop()