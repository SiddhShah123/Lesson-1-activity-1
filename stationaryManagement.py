import tkinter as tk
from tkinter import messagebox ,ttk

class Stationary :
    def __init__(self,root):
        root.title("Stationary Management App")
        root.geometry("600x500")
        self.menu = {"PENCIL":1, "PEN":2,"RUBBER":1.5,"RULER":3,"PENCIL CASE":5,"GLUE STICK":2}
        self.entries = {}
        self.label = {}
        frame = ttk.Frame(root,padding=20)
        frame.pack(expand=True)
        ttk.Label(frame,text="Stationary Order Management",font=("Arial",18,"bold")).grid(columnspan=2,pady=10)
        for i ,(item,price) in enumerate(self.menu.items(),1):
            label = ttk.Label(frame,text=f"{item} (${price}):")
            label.grid(row=i,column=0,padx=10,pady=5)
            self.label[item] = label

            entry = ttk.Entry(frame,width=8)
            entry.grid(row=i,column=1)
            self.entries[item] = entry

        self.currency = tk.StringVar(value="USD")
        ttk.Label(frame,text="Currency:").grid(row=7,column=0)
        ttk.Combobox(frame,textvariable=self.currency,values=["USD","INR"],state="readonly").grid(row=7,column=1)
        self.currency.trace_add("write",self.update_prices)
        ttk.Button(frame,text="Place Order",command=self.order).grid(row=8,columnspan=2,pady=15)
    def update_prices(self,*args):
        symbol = "₹" if self.currency.get() == "INR" else "$"
        rate = 92 if symbol == "₹" else 1 

        for item ,label in self.label.items():
            label.config(text=f"{item}({symbol}{self.menu[item]*rate}):")

    def order(self):
        symbol = "₹" if self.currency.get() == "INR" else "$"
        rate = 92 if symbol == "₹" else 1 
        total = 0
        summary = "Order Summary:\n"

        for item,entry in self.entries.items():
            q = entry.get()
            if q.isdigit() and int(q)>0:
                price = self.menu[item]*rate
                cost= int(q)*price
                total += cost
                summary += f"{item}:{q}x{symbol}{price}= {symbol}{cost}\n"

        if total :
            messagebox.showinfo("Sationary bought",summary +f"\ntotal:{symbol}{total}")
        else:
            messagebox.showerror("Error","Please order at least one item.")

root =tk.Tk()
app = Stationary(root)
root.mainloop()