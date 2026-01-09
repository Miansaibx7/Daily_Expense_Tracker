import tkinter as tk
import numpy as np
from tkinter import filedialog
import csv
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# Calculate monthly total, average, highest expense
class Functions:
    def avge(self,data):return np.mean(data)
    def highest(self,data):return np.max(data)
    def total(self,data): return np.sum(data)

root =tk.Tk()
class Expense:
    def __init__(self,root):
        self.root = root
        self.func = Functions()
        self.root.title('Daily Expense Tracker')
        self.root.geometry('600x600')
        self.created_at = datetime.now().strftime('%I:%M %p')
        self.expense_data = []
# Current_Time:
        current_time = datetime.now().strftime('%Y-%m-%d  %I:%M %p')
        self.time_label = tk.Label(self.root, text=f"Current Time: {current_time}", font=('Arial', 12,'bold'), fg='#00FF00')
        self.time_label.pack(pady=5)
    
    # Frame
        self.frame = tk.Frame(self.root)
        self.frame.pack()

    # Label
        self.date_label = tk.Label(self.frame,text="Date",font=('Arial',15,'bold'))
        self.date_label.grid(row=0,column=1,pady=3)
    # Entry 
        self.date_entry = tk.Entry(self.frame,width=14,font=('Arial',14))
        self.date_entry.grid(row=1,column=1,pady=6)
    # Label
        self.category_label = tk.Label(self.frame,text="Category",font=('Arial',15,'bold'))
        self.category_label.grid(row=0,column=2,pady=3)
    # Entry 
        self.category_entry = tk.Entry(self.frame,width=14,font=('Arial',14))
        self.category_entry.grid(row=1,column=2,pady=6)
    # Label
        self.amount_label = tk.Label(self.frame,text="Amount",font=('Arial',15,'bold'))
        self.amount_label.grid(row=0,column=3,pady=3)
    # Entry 
        self.amount_entry = tk.Entry(self.frame,width=14,font=('Arial',14))
        self.amount_entry.grid(row=1,column=3,pady=6)
    # frame for buttons
        self.frame_btn = tk.Frame(root)
        self.frame_btn.pack()

    # Buttons
        self.btn_submit = tk.Button(self.frame_btn,text="Submit",width=10,command=self.submit,font=('Arial',10))
        self.btn_submit.grid(row=1,column=0,pady=10)

        self.btn_avg = tk.Button(self.frame_btn,text="Average",width=10,command=self.avg,font=('Arial',10))
        self.btn_avg.grid(row=1,column=3,pady=10)

        self.btn_high = tk.Button(self.frame_btn,text="Highest",width=10,command=self.high,font=('Arial',10))
        self.btn_high.grid(row=1,column=5,pady=10)

        self.btn_save = tk.Button(self.frame_btn,text="Save/File",width=10,command=self.save,font=('Arial',10))
        self.btn_save.grid(row=2,column=0,pady=10)
    
        self.btn_load = tk.Button(self.frame_btn,text="Load/Files",width=10,command=self.load,font=('Arial',10))
        self.btn_load.grid(row=2,column=3,pady=10)
    
        self.btn_clear = tk.Button(self.frame_btn,text="Clear",width=10,command=self.clear,font=('Arial',10))
        self.btn_clear.grid(row=2,column=5,pady=10)

        self.btn_total = tk.Button(self.frame_btn, text="Total", width=10, command=self.total, font=('Arial',10))
        self.btn_total.grid(row=3, column=3, pady=10)
# Flow chart
        self.btn_graph = tk.Button(self.frame_btn, text="Show Chart", width=10, command=self.show_chart, font=('Arial', 10))
        self.btn_graph.grid(row=3, column=0, pady=10)

# Result_Label
        self.result_label = tk.Label(root,text='',font=('Arial',20),fg='blue')
        self.result_label.pack()

    def submit(self):
        date = self.date_entry.get().strip()
        category = self.category_entry.get().strip()
        try:
            amount = float(self.amount_entry.get())
            self.expense_data.append([date,category,amount])
            self.result_label.config(text="Expense added.")
        except:
            self.result_label.config(text='Invaild Amount')

            
    def avg(self):
         amounts = [entry[2]for entry in self.expense_data]
         if amounts:
             result = self.func.avge(amounts)
             self.result_label.config(text=f"Average: {result:.2f}")
         else:
            self.result_label.config(text='No Data.')


    def high(self):
        amounts = [entry[2]for entry in self.expense_data]
        if amounts:
         result = self.func.highest(amounts)
         self.result_label.config(text=f'Highest: {result:.2f}')
        else:
            self.result_label.config(text='No Data.')


    def save(self):
        file_path = filedialog.asksaveasfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv')])
        try:
            if file_path:
                with open(file_path,'w',newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Date','Category','Amount'])
                    writer.writerows(self.expense_data)
                self.result_label.config(text="Data saved.")
        except:
             self.result_label.config(text="Error saving file.")


    def load(self):
        file_path = filedialog.askopenfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv'),('JSON Files','*.json')])
        if file_path:
         try:
              with open(file_path,'r') as file:
                 reader = csv.reader(file)
                 next(reader)
                 self.expense_data = []
                 for row in reader:
                     date,category,amount = row
                     self.expense_data.append([date,category,float(amount)])
              self.result_label.config(text='Data loaded.') 
         except:
                self.result_label.config(text="Error loading file.")   

    def clear(self):
        self.date_entry.delete(0,tk.END)
        self.amount_entry.delete(0,tk.END)
        self.category_entry.delete(0,tk.END)
        self.result_label.config(text='')

    def total(self):
            totals = [entry[2]for entry in self.expense_data]
            if totals:
                result = self.func.total(totals)
                self.result_label.config(text=f"Total: {result:.2f}")
            else:
                self.result_label.config(text='No Data.')

# Chart
    def show_chart(self):
      if not self.expense_data:
        self.result_label.config(text="No Data to Chart.")
        return

    # Summarize totals by category
      category_totals = {}
      for entry in self.expense_data:
        category = entry[1]
        amount = entry[2]
        category_totals[category] = category_totals.get(category, 0) + amount

    # Prepare data for plotting
        categories = list(category_totals.keys())
        totals = list(category_totals.values())

    # Create the figure
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(categories, totals, color='skyblue')
        ax.set_title("Expenses by Category")
        ax.set_ylabel("Amount")
        ax.set_xlabel("Category")
        plt.xticks(rotation=45)

    # Remove previous chart if any
      for widget in self.root.pack_slaves():
        if isinstance(widget, FigureCanvasTkAgg):
            widget.destroy()

    # Embed chart in GUI
      canvas = FigureCanvasTkAgg(fig, master=self.root)
      canvas.draw()
      canvas.get_tk_widget().pack(pady=10)

app = Expense(root)
root.mainloop()