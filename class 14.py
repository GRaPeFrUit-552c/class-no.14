#da best neels part1!
import tkinter as tk
 
from tkinter import messagebox
 
def calculate_bill():
    try:
        #get users energy usage
        units = float(unit_entry.get())
 
        #if input is negative show error
        if units<0:
            messagebox.showerror("Error", "Energy usage cannot be negative.")
            return
       
        #calculate bill
        if units <= 100:
            bill = units * 0.12
        elif units <= 300:
            bill = 100 * 0.12 + (units - 100) * 0.15
        else:
            bill = 100 * 0.12 + 200 * 0.15 + (units - 300) * 0.20
 
        #display bill
        result_label.config(text=f"Electricity Bill: ${bill:.2f}")
 
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number of units!")
 #part2 of awesome neel
#creates main window
root = tk.Tk()
 
#window title
root.title("Electricity Bill Calculator")
 
#creates text entries, labels, and buttons
unit_label = tk.Label(root, text="Enter the number of units (kWh):")
unit_label.pack(pady=10)
 
unit_entry = tk.Entry(root)
unit_entry.pack(pady=5)
 
calcualte_button = tk.Button(root, text="Calculate Bill", command=calculate_bill)
calcualte_button.pack(pady=10)
 
result_label = tk.Label(root, text="Energy Bill: $0.00")
result_label.pack(pady=20)
 
#runs the loop
root.mainloop()
 
#event = when user interacts with the computer, such as clicking a button or entering text
#the happy boys neels part 3
appliances=["Television","Refrigorator","Washer\Dryer Machine","Laptop","Desktop Computer","Mechanical Wind Fan"]
selected_vars={}
for appliance in appliances:
 var=tk.IntVar()
chk=tk.Checkbutton(input_frame, text=appliance, variable=var)
chk.pack(anchor='w')
selected_vars[appliance]=var
result_label=tk.Label(root, text="Appliance usage will appear here.",font=("Arial",12))
result_label.pack(pady=20)
def calculate():
 selected_appliances=[app for app,var in selected_vars.items()if var.get()==1]
 if selected_appliances:
     result_label.config(text=f"Selected Appliances:{','.join(selected_appliances)}")
 else:
     result_label.config(text="No appliances picked\selected")

btn=tk.Button(root, text="Calculate", command=calculate)
btn.pack(pady=10)
root.mainloop()
