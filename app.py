from tkinter import ttk,messagebox
import customtkinter as ctk
from datetime import datetime
import matplotlib.pyplot as plt
import os
import json

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.state("zoomed")
        self.update()
        self.title("Money Manager")
        ctk.set_appearance_mode("dark")

        self.user_file="user.json"
        self.data_file="data.json"

        self.colors={
            "background":"#183059",
            "head":"#20508C",
            "hover":"#AF5B5B",
            "expense":"#4d1f1f",
            "income":"#1f4d2b",
            "button":"#E07A5F",
            "frame":"#276FBF",
            "pry":"#81B29A",
            "scy":"#B5FFE1",
            "field":"#46ACC2"
        }

        self.balance=0
        self.expense=0
        self.user_name=""
        self.configure(fg_color=self.colors["background"])
        self.login_window()

    def login_window(self):

        self.login_frame=ctk.CTkFrame(self,fg_color=self.colors["frame"])
        self.title("Login Window")
        self.login_frame.pack(fill="both",expand=True)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(self.login_frame,text="Money Manager",font=("arial",36,"bold"),text_color=self.colors["pry"]).grid(row=0,column=0,columnspan=2,pady=30)
        ctk.CTkLabel(self.login_frame,text="Login Screen",font=("Arial",24),text_color=self.colors["scy"]).grid(row=1,column=0,columnspan=2,pady=15)

        ctk.CTkLabel(self.login_frame,text="Username",font=("arial",16),text_color=self.colors["scy"]).grid(row=2,column=0,pady=20,padx=15)
        self.username=ctk.CTkEntry(self.login_frame,fg_color=self.colors["field"])
        self.username.grid(row=2,column=1,pady=20,padx=15)

        ctk.CTkLabel(self.login_frame,text="Password",font=("arial",16),text_color=self.colors["scy"]).grid(row=3,column=0,pady=20,padx=15)
        self.password=ctk.CTkEntry(self.login_frame,show="*",fg_color=self.colors["field"])
        self.password.grid(row=3,column=1,pady=20,padx=15)

        ctk.CTkButton(self.login_frame,text="Login",command=self.login,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=4,column=0,pady=20,padx=25)
        ctk.CTkButton(self.login_frame,text="Register",command=self.register_window,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=4,column=1,pady=20,padx=25)



        self.after(100, lambda: self.username.focus())
        self.username.bind("<Return>", lambda event: self.password.focus())
        self.password.bind("<Return>", self.login)
    
    def login(self,event=None):
        username = self.username.get().strip()
        password = self.password.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password!")
            return
        
        users = self.load_users()
        
        if username in users and users[username] == password:
            self.user_name=username
            self.open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
    
    def load_users(self):
        if os.path.exists(self.user_file):
            with open(self.user_file, 'r') as f:
                return json.load(f)
 
    def register_window(self):
        self.login_frame.destroy()
 
        self.register_frame=ctk.CTkFrame(self,fg_color=self.colors["frame"])
        self.register_frame.pack(fill="both",expand=True)
        self.register_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(self.register_frame,text="Money Manager Registration",font=("arial",36,"bold"),text_color=self.colors["pry"]).grid(row=0,column=0,columnspan=2,pady=20,padx=30)
        ctk.CTkLabel(self.register_frame,text="Registration",font=("arial",24),text_color=self.colors["scy"]).grid(row=1,column=0,columnspan=2,pady=30)

        ctk.CTkLabel(self.register_frame,text="New Username",font=("arial",16),text_color=self.colors["scy"]).grid(row=2,column=0,pady=15,padx=15)
        self.new_username=ctk.CTkEntry(self.register_frame,fg_color=self.colors["field"])
        self.new_username.grid(row=2,column=1,pady=15,padx=15)
        ctk.CTkLabel(self.register_frame,text="New Password",font=("arial",16),text_color=self.colors["scy"]).grid(row=3,column=0,pady=15,padx=15)
        self.new_password=ctk.CTkEntry(self.register_frame,show="*",fg_color=self.colors["field"])
        self.new_password.grid(row=3,column=1,pady=15,padx=15)

        ctk.CTkLabel(self.register_frame,text="Authentication",font=("arial",24),text_color=self.colors["scy"]).grid(row=4,column=0,columnspan=2,pady=30)

        ctk.CTkLabel(self.register_frame,text="Username",font=("arial",16),text_color=self.colors["scy"]).grid(row=5,column=0,pady=15,padx=15)
        self.pv_username=ctk.CTkEntry(self.register_frame,fg_color=self.colors["field"])
        self.pv_username.grid(row=5,column=1,pady=15,padx=15)
        ctk.CTkLabel(self.register_frame,text="Password",font=("arial",16),text_color=self.colors["scy"]).grid(row=6,column=0,pady=15,padx=15)
        self.pv_password=ctk.CTkEntry(self.register_frame,show="*",fg_color=self.colors["field"])
        self.pv_password.grid(row=6,column=1,pady=15,padx=15)

        ctk.CTkButton(self.register_frame,text="<- Back",command=self.back,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=7,column=0,pady=15,padx=25)
        ctk.CTkButton(self.register_frame,text="Register",command=self.register,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=7,column=1,pady=15,padx=25)

        self.after(100, lambda: self.new_username.focus())
        self.new_username.bind("<Return>", lambda event: self.new_password.focus())
        self.new_password.bind("<Return>", lambda event: self.pv_username.focus())
        self.pv_username.bind("<Return>", lambda event: self.pv_password.focus())
        self.pv_password.bind("<Return>", self.register)

    def register(self):
        pv_user=self.pv_username.get().strip()
        pv_pass=self.pv_password.get().strip()
        new_user=self.new_username.get().strip()
        new_pass=self.new_password.get().strip()

        if not pv_user or not pv_pass or not new_user or not new_pass:
            messagebox.showerror("Error", "Please fill all enteries!")
            return
        
        users = self.load_users()
        
        if pv_user in users and users[pv_user] == pv_pass:
            users[new_user]=new_pass
            with open(self.user_file,"w") as f:
                json.dump(users,f)

        else:
            messagebox.showerror("Error", "Invalid username or password!")

        self.register_frame.destroy()  
        self.login_window()

    def back(self):
        self.register_frame.destroy()
        self.login_window()
    
    def open_dashboard(self):
        self.login_frame.pack_forget()

        self.dashboard_frame=ctk.CTkFrame(self,fg_color=self.colors["background"])
        self.dashboard_frame.pack(fill="both",expand=True)

        self.header_frame = ctk.CTkFrame(self.dashboard_frame,fg_color=self.colors["head"])
        self.header_frame.pack(fill="x", pady=20, padx=20)
        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(1, weight=1)
        self.header_frame.grid_columnconfigure(2, weight=1)
        self.header_frame.grid_columnconfigure(3, weight=1)

        ctk.CTkLabel(self.header_frame,text="Dashboard Money Manager",font=("Segoe UI",40,"bold","italic"),text_color=self.colors["pry"]).grid(row=0,column=0,pady=30,padx=30,sticky="w")
        self.balance_label=ctk.CTkLabel(self.header_frame,text=f"Balance:₹{self.balance}",font=("arial",28),text_color=self.colors["scy"])
        self.balance_label.grid(row=0,column=1,pady=30,padx=30)
        self.expense_label=ctk.CTkLabel(self.header_frame,text=f"Expense:₹{self.expense}",font=("arial",28),text_color=self.colors["scy"])
        self.expense_label.grid(row=0,column=2,pady=30,padx=30)
        ctk.CTkLabel(self.header_frame,text=f"User: {self.user_name}",font=("arial",18),text_color=self.colors["scy"]).grid(row=0,column=3,pady=30,padx=30,sticky="w")
        ctk.CTkButton(self.header_frame,text="Logout",command=self.logout,font=("arial",18),fg_color=self.colors["button"],height=22,width=50).grid(row=0,column=3,pady=30,padx=30,sticky="e")

        self.button_frame=ctk.CTkFrame(self.dashboard_frame,fg_color=self.colors["head"])
        self.button_frame.pack(fill="x",pady=20,padx=20)
        self.button_frame.grid_columnconfigure(0, weight=1)
        self.button_frame.grid_columnconfigure(1, weight=1)
        self.button_frame.grid_columnconfigure(2, weight=1)
        self.button_frame.grid_columnconfigure(3, weight=1)
        self.button_frame.grid_columnconfigure(4, weight=1)

        ctk.CTkButton(self.button_frame,text="Expense Graphs",command=self.plot_window,width=150,height=40,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=0,column=0,pady=15,padx=20)
        ctk.CTkButton(self.button_frame,text="Delete",command=self.delete,width=150,height=40,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=0,column=1,pady=15,padx=20)
        ctk.CTkButton(self.button_frame,text="Edit",command=self.edit_window,width=150,height=40,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=0,column=2,pady=15,padx=20)
        ctk.CTkButton(self.button_frame,text="Add Income",command=self.add_income,width=150,height=40,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=0,column=3,pady=15,padx=20)
        ctk.CTkButton(self.button_frame,text="Add Expense",command=self.add_expense,width=150,height=40,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=0,column=4,pady=15,padx=20)

        self.table_frame = ctk.CTkFrame(self.dashboard_frame,fg_color=self.colors["background"])
        self.table_frame.pack(fill="both", expand=True, padx=20, pady=20)
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",background="#2b2b2b",foreground="white",fieldbackground=self.colors["background"],rowheight=30,font=("Segoe UI", 16))
        style.configure("Treeview.Heading",background=self.colors["head"],foreground="white",font=("Segoe UI", 16, "bold"))
        style.map("Treeview",background=[("selected", self.colors["pry"])])
        style.map("Treeview.Row",background=[("hover", self.colors["hover"])])
        style.map("Treeview.Heading",background=[("active", self.colors["frame"])])

        self.table=ttk.Treeview(self.table_frame,columns=("No.","Reason","Amount","Category","Date&Time"),show="headings",height=15)
        
        self.table.tag_configure("income", background=self.colors["income"])
        self.table.tag_configure("expense", background=self.colors["expense"])

        self.table.heading("No.",text="S.No.")
        self.table.heading("Reason",text="Description")
        self.table.heading("Amount",text="Amount")
        self.table.heading("Category",text="Category")
        self.table.heading("Date&Time",text="Date&Time")

        self.table.column("No.",width=50,anchor="center")
        self.table.column("Reason",width=700,anchor="center")
        self.table.column("Amount",width=300,anchor="center")
        self.table.column("Category",width=300,anchor="center")
        self.table.column("Date&Time",width=300,anchor="center")

        scrollbar = ttk.Scrollbar(self.table_frame, orient=ctk.VERTICAL, command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(fill="both",expand=True)

        for row in self.table.get_children():
            self.table.delete(row)

        self.load_transactions()

    def add_expense(self):

        self.add_frame=ctk.CTkToplevel(self,fg_color=self.colors["frame"])
        self.add_frame.title("Add Transaction Window")
        self.add_frame.resizable(False,False)
        self.add_frame.grab_set()

        ctk.CTkLabel(self.add_frame,text="Add Expense",font=("arial",24,"bold"),text_color=self.colors["pry"]).grid(row=0,column=0,columnspan=2,padx=30,pady=20)

        ctk.CTkLabel(self.add_frame,text="Description",font=("arial",24),text_color=self.colors["scy"]).grid(row=1,column=0,padx=30,pady=20)
        self.purpose=ctk.CTkEntry(self.add_frame,fg_color=self.colors["field"])
        self.purpose.grid(row=1,column=1,padx=30,pady=20)

        ctk.CTkLabel(self.add_frame,text="Amount",font=("arial",24),text_color=self.colors["scy"]).grid(row=2,column=0,padx=30,pady=20)
        self.amount=ctk.CTkEntry(self.add_frame,fg_color=self.colors["field"])
        self.amount.grid(row=2,column=1,padx=30,pady=20)

        self.cat=["Food","College","Fun","Essential","Miscellaneous"]
        self.category=ctk.CTkOptionMenu(self.add_frame,values=self.cat,width=150,height=30,font=("arial",16),fg_color=self.colors["field"])
        self.category.grid(row=3,column=0,columnspan=2,padx=30,pady=20)
        self.category.set("Select Category")

        enter=ctk.CTkButton(self.add_frame,text="Add Expense",command= self.submit_expense,fg_color=self.colors["button"],hover_color=self.colors["hover"],width=150,height=30,font=("arial",16))
        enter.grid(row=4,column=0,columnspan=2,padx=30,pady=20)

        self.after(100, lambda: self.purpose.focus())
        self.purpose.bind("<Return>", lambda event: self.amount.focus())
        self.purpose.bind(lambda event: self.category.focus())
        self.amount.bind("<Return>", self.submit_expense)

    def add_income(self):

        self.add_frame=ctk.CTkToplevel(self,fg_color=self.colors["frame"])
        self.add_frame.title("Add Transaction Window")
        self.add_frame.grab_set()

        ctk.CTkLabel(self.add_frame,text="Add Income",font=("arial",24,"bold"),text_color=self.colors["pry"]).grid(row=0,column=0,columnspan=2,padx=30,pady=20)

        ctk.CTkLabel(self.add_frame,text="Description",font=("arial",24),text_color=self.colors["scy"]).grid(row=1,column=0,padx=30,pady=20)
        self.purpose=ctk.CTkEntry(self.add_frame,fg_color=self.colors["field"])
        self.purpose.grid(row=1,column=1,padx=30,pady=20)

        ctk.CTkLabel(self.add_frame,text="Amount",font=("arial",24),text_color=self.colors["scy"]).grid(row=2,column=0,padx=30,pady=20)
        self.amount=ctk.CTkEntry(self.add_frame,fg_color=self.colors["field"])
        self.amount.grid(row=2,column=1,padx=30,pady=20)

        self.cat=["Food","College","Fun","Essential","Miscellaneous"]
        self.category=ctk.CTkOptionMenu(self.add_frame,values=self.cat,width=150,height=30,font=("arial",16),fg_color=self.colors["field"])
        self.category.grid(row=3,column=0,columnspan=2,padx=30,pady=20)
        self.category.set("Select Category")

        enter=ctk.CTkButton(self.add_frame,text="Add Income",command= self.submit_income,fg_color=self.colors["button"],hover_color=self.colors["hover"],width=150,height=30,font=("arial",16))
        enter.grid(row=4,column=0,columnspan=2,padx=30,pady=20)

        self.after(100, lambda: self.purpose.focus())
        self.purpose.bind("<Return>", lambda event: self.amount.focus())
        self.purpose.bind(lambda event: self.category.focus())
        self.amount.bind("<Return>", self.submit_income)

    def edit_window(self):

        self.edit_frame=ctk.CTkToplevel(self,fg_color=self.colors["frame"])
        self.edit_frame.title("Edit Transaction Window")
        self.edit_frame.grab_set()

        self.selected = self.table.focus()

        if not self.selected:
            messagebox.showerror("Error", "Please select a transaction")
            self.edit_frame.destroy()
            return {}
        else:
            self.item = self.table.item(self.selected)
            self.values = self.item["values"]

            ctk.CTkLabel(self.edit_frame,text="Edit Transaction",font=("arial",24,"bold"),text_color=self.colors["pry"]).grid(row=0,column=0,columnspan=3,padx=30,pady=20)

            ctk.CTkLabel(self.edit_frame,text="Description",font=("arial",24),text_color=self.colors["scy"]).grid(row=1,column=0,padx=30,pady=20)
            self.new_purpose=ctk.CTkEntry(self.edit_frame,fg_color=self.colors["field"])
            self.new_purpose.grid(row=1,column=1,padx=30,pady=20)
            self.new_purpose.insert(0, self.values[1])

            ctk.CTkLabel(self.edit_frame,text="Amount",font=("arial",24),text_color=self.colors["scy"]).grid(row=2,column=0,padx=30,pady=20)
            self.new_amount=ctk.CTkEntry(self.edit_frame,fg_color=self.colors["field"])
            self.new_amount.grid(row=2,column=1,padx=30,pady=20)
            self.new_amount.insert(0, self.values[2])

            self.cat=["Food","College","Fun","Essential","Miscellaneous"]
            self.new_category=ctk.CTkOptionMenu(self.edit_frame,values=self.cat,width=150,height=30,font=("arial",16),fg_color=self.colors["field"])
            self.new_category.grid(row=3,column=0,columnspan=2,padx=30,pady=20)
            self.new_category.set(self.values[3])

            ED=ctk.CTkButton(self.edit_frame,text="Edit",command= self.edit,width=150,height=30,font=("arial",16),fg_color=self.colors["button"],hover_color=self.colors["hover"])
            ED.grid(row=4,column=0,columnspan=3,padx=30,pady=20)

        self.after(100, lambda: self.new_purpose.focus())
        self.new_purpose.bind("<Return>", lambda event: self.new_amount.focus())
        self.new_amount.bind("<Return>", self.edit)

    def submit_expense(self,event=None):
        reason=self.purpose.get().strip()
        amount=int(self.amount.get().strip())
        cat=self.category.get().strip()
        id=len(self.table.get_children()) + 1
        now=datetime.now().strftime("%d/%m/%y %H:%M")

        if (int(self.amount.get().strip())<0):
            messagebox.showerror("Error","Do not enter any \"-\" sign")
            return{}
        
        elif(cat not in self.cat):
            messagebox.showerror("Error","Select a Category!")
            return {}

        else:
            eamount=f"-{amount}"
            self.balance-=amount
            self.expense+=amount
            self.table.insert("","end",values=(id,reason,eamount,cat,now),tags=("expense",))

        self.balance_label.configure(text=f"Balance: ₹{self.balance}")
        self.expense_label.configure(text=f"Expense: ₹{self.expense}")

        self.save_transactions()
        self.add_frame.destroy()

    def submit_income(self,event=None):
        reason=self.purpose.get().strip()
        amount=int(self.amount.get().strip())
        cat=self.category.get().strip()
        id=len(self.table.get_children()) + 1
        now=datetime.now().strftime("%d/%m/%y %H:%M")

        if (int(self.amount.get().strip())<0):
            messagebox.showerror("Error","Do not enter any \"-\" sign")
            return{}
        
        elif(cat not in self.cat):
            messagebox.showerror("Error","Select a Category!")
            return {}
        
        else:
            iamount=f"+{amount}"
            self.balance+=amount
            self.table.insert("","end",values=(id,reason,iamount,cat,now),tags=("income",))

        self.balance_label.configure(text=f"Balance: ₹{self.balance}")
        self.expense_label.configure(text=f"Expense: ₹{self.expense}")

        self.save_transactions()
        self.add_frame.destroy()

    def edit(self,event=None):
        new_reason=self.new_purpose.get().strip()
        new_amount=int(self.new_amount.get().strip())
        new_category=self.new_category.get().strip()
        new_now=datetime.now().strftime("%d/%m/%y %H:%M")
        old_amount=int(self.values[2])

        if new_reason:
                self.values[1]=new_reason
        if new_amount:
            self.values[2]=new_amount
            self.balance=self.balance-old_amount+new_amount
            if (old_amount < 0):
                self.expense-=abs(old_amount)
            if(new_amount < 0):
                self.expense+=abs(new_amount)
        self.values[3]=new_category
        self.values[4]=new_now
        if(new_amount>0):
            self.table.item(self.selected,values=self.values,tags=("income",))
        elif(new_amount<0):
            self.table.item(self.selected,values=self.values,tags=("expense",))

        self.balance_label.configure(text=f"Balance: ₹{self.balance}")
        self.expense_label.configure(text=f"Expense: ₹{self.expense}")
            
        self.save_transactions()
        self.edit_frame.destroy()

    def delete(self):

        self.selected = self.table.focus()

        if not self.selected:
            messagebox.showerror("Error", "Please select a transaction")
            self.edit_frame.destroy()
            return {}
        else:
            self.item = self.table.item(self.selected)
            self.values = self.item["values"]
            old_amount=int(self.values[2])
            if(old_amount<0):
                self.expense-=abs(old_amount)
                self.balance+=abs(old_amount)
            elif(old_amount>0):
                self.balance-=old_amount
            self.table.delete(self.selected)

        self.balance_label.configure(text=f"Balance: ₹{self.balance}")
        self.expense_label.configure(text=f"Expense: ₹{self.expense}")
            
        self.update_sno()
        self.save_transactions()

    def logout(self):
        self.dashboard_frame.destroy()

        self.user_name=""
        self.balance=0
        self.expense=0

        self.login_window()
            
    def save_transactions(self):
        file_name = f"{self.user_name}_data.json"
        data=[]

        for row in self.table.get_children():
            value=self.table.item(row)["values"]

            data.append({
                "id":value[0],
                "purpose":value[1],
                "amount":value[2],
                "category":value[3],
                "date":value[4]
            })
        with open(file_name,"w") as f:
            json.dump(data,f,indent=4)

    def load_transactions(self):
        file_name = f"{self.user_name}_data.json"

        if not os.path.exists(file_name):
            return

        with open(file_name, "r") as f:
            data = json.load(f)

        for t in data:
            if(int(t["amount"])>0):
                self.table.insert("", "end", values=(t["id"], t["purpose"], t["amount"],t["category"], t["date"]),tags=("income",))
            elif(int(t["amount"])<0):
                self.table.insert("", "end", values=(t["id"], t["purpose"], t["amount"],t["category"], t["date"]),tags=("expense",))

        self.summary()

    def summary(self):
        for row in self.table.get_children():
            value=self.table.item(row)["values"]
            amount=int(value[2])
            if(amount>0):
                self.balance+=amount
            if(amount<0):
                self.balance-=abs(amount)
                self.expense+=abs(amount)

        self.balance_label.configure(text=f"Balance: ₹{self.balance}")
        self.expense_label.configure(text=f"Expense: ₹{self.expense}")

    def update_sno(self):
        for i, r in enumerate(self.table.get_children(), start=1):
            values = list(self.table.item(r, "values"))
            values[0] = i
            self.table.item(r, values=values)

    def plot_window(self):
        self.plot_frame=ctk.CTkToplevel(self,fg_color=self.colors["frame"])
        self.plot_frame.title("Plot Expense Graphs")
        self.plot_frame.grab_set()

        ctk.CTkLabel(self.plot_frame,text="Select the graph you want to plot",font=("arial",24),text_color=self.colors["pry"]).grid(row=0,column=0,pady=35,padx=30)
        ctk.CTkButton(self.plot_frame,text="Bar Graph of all the Expenses",command=self.bar_plot,font=("arial",18),width=300,height=40,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=1,column=0,pady=15,padx=25)
        ctk.CTkButton(self.plot_frame,text="Pie Chart of all the Expenses",command=self.pie_plot,font=("arial",18),width=300,height=40,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=2,column=0,pady=15,padx=25)
        ctk.CTkButton(self.plot_frame,text="Bar Graph of Monthly the Expenses",command=self.mbar_plot,font=("arial",18),width=300,height=40,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=3,column=0,pady=15,padx=25)
        ctk.CTkButton(self.plot_frame,text="Pie Chart of Monthly the Expenses",command=self.mpie_plot,font=("arial",18),width=300,height=40,fg_color=self.colors["button"],hover_color=self.colors["hover"]).grid(row=4,column=0,pady=15,padx=25)

    def bar_plot(self):
        categories={}
        for row in self.table.get_children():
            value=self.table.item(row)["values"]
            amount=int(value[2])
            cat=value[3]
            if(amount<0):
                amount=abs(amount)
                if cat in categories:
                    categories[cat]+=amount
                else:
                    categories[cat]=amount

        labels=list(categories.keys())
        sizes=list(categories.values())

        plt.bar(labels,sizes)
        plt.title("All Expense Bar Graph")
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

        self.plot_frame.destroy()
 
    def pie_plot(self):
        categories={}
        for row in self.table.get_children():
            value=self.table.item(row)["values"]
            amount=int(value[2])
            cat=value[3]
            if(amount<0):
                amount=abs(amount)
                if cat in categories:
                    categories[cat]+=amount
                else:
                    categories[cat]=amount

        labels=list(categories.keys())
        sizes=list(categories.values())

        plt.pie(sizes,labels=labels,autopct='%1.1f%%',startangle=90)
        plt.title("All Expense Pie Chart")

        plt.tight_layout()
        plt.show()

        self.plot_frame.destroy()
 
    def mbar_plot(self):

        self.month()
        labels=list(self.months.keys())
        sizes=list(self.months.values())

        plt.bar(labels,sizes)
        plt.title("Monthly Expense Bar Graph")
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

        self.plot_frame.destroy()
 
    def mpie_plot(self):
        self.month()
        labels=list(self.months.keys())
        sizes=list(self.months.values())

        plt.pie(sizes,labels=labels,autopct='%1.1f%%',startangle=90)
        plt.title("Monthly Expense Pie Chart")

        plt.tight_layout()
        plt.show()

        self.plot_frame.destroy()

    def month(self):
        self.months={}
        m={"01":"January","02":"february","03":"March","04":"April",
           "05":"May","06":"June","07":"July","08":"August",
           "09":"September","10":"October","11":"Novenber","12":"December"}
        for row in self.table.get_children():
            value=self.table.item(row)["values"]
            amount=int(value[2])
            date=value[4]

            month=date.split("/")[1]
            mon=m[month]

            if mon not in self.months:
                self.months[mon]=0
            if mon in self.months:
                if amount<0:
                    self.months[mon]+=abs(amount)

if __name__ == "__main__":
    app = App()
    app.mainloop()