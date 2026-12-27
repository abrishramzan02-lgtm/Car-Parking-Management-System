
import tkinter as tk
from tkinter import messagebox

cars = {}

def get_rate(cc):
    if cc <= 660:
        return 50
    elif cc <= 1000:
        return 100
    elif cc <= 1300:
        return 150
    else:
        return 200

def calculate(event=None):
    try:
        cc = int(cc_entry.get())
        hours = int(hours_entry.get())
        if cc > 0 and hours > 0:
            total = get_rate(cc) * hours
            price_label.config(text=f"Estimated Fee: Rs. {total}")
        else:
            price_label.config(text="Estimated Fee: Rs. 0")
    except ValueError:
        price_label.config(text="Estimated Fee: Rs. 0")

def refresh_slots():
    for number, button in slot_buttons.items():
        if number in cars:
            button.config(
                text=f"SLOT {number}\nOCCUPIED",
                bg="#e05252"
            )
        else:
            button.config(
                text=f"SLOT {number}\nAVAILABLE",
                bg="#39a96b"
            )

def select_slot(number):
    slot_entry.delete(0, tk.END)
    slot_entry.insert(0, str(number))

def park_car():
    plate = plate_entry.get().strip().upper()
    owner = owner_entry.get().strip()

    try:
        cc = int(cc_entry.get())
        hours = int(hours_entry.get())
        slot = int(slot_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers.")
        return

    if not plate or not owner:
        messagebox.showerror("Error", "Enter plate number and owner name.")
        return

    if cc <= 0 or hours <= 0:
        messagebox.showerror("Error", "CC and hours must be greater than zero.")
        return

    if slot < 1 or slot > 8:
        messagebox.showerror("Error", "Select a slot from 1 to 8.")
        return

    for details in cars.values():
        if details[0] == plate:
            messagebox.showerror("Error", "This car is already parked.")
            return

    if slot in cars:
        messagebox.showerror("Error", "This slot is occupied.")
        return

    total = get_rate(cc) * hours
    cars[slot] = [plate, owner, cc, hours, total]

    refresh_slots()

    messagebox.showinfo(
        "Success",
        f"Car parked successfully!\n"
        f"Plate: {plate}\n"
        f"Owner: {owner}\n"
        f"Engine CC: {cc}\n"
        f"Hours: {hours}\n"
        f"Slot: {slot}\n"
        f"Total Fee: Rs. {total}"
    )

    plate_entry.delete(0, tk.END)
    owner_entry.delete(0, tk.END)
    cc_entry.delete(0, tk.END)
    hours_entry.delete(0, tk.END)
    slot_entry.delete(0, tk.END)
    price_label.config(text="Estimated Fee: Rs. 0")

def remove_car():
    try:
        slot = int(slot_entry.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a slot number or click a parking slot first."
        )
        return

    if slot not in cars:
        messagebox.showerror("Error", "This slot is already empty.")
        return

    details = cars.pop(slot)
    refresh_slots()

    messagebox.showinfo(
        "Car Removed",
        f"Car removed successfully!\n"
        f"Plate: {details[0]}\n"
        f"Parking Fee: Rs. {details[4]}"
    )

    slot_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Car Parking Management System")
root.geometry("900x720")
root.minsize(850, 680)
root.configure(bg="#eaf1f8")

header = tk.Frame(root, bg="#17365d", height=72)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="CAR PARKING MANAGEMENT SYSTEM",
    font=("Times New Roman", 19, "bold"),
    bg="#17365d",
    fg="white"
).pack(pady=(12, 2))

tk.Label(
    header,
    text="Manage parking slots and vehicle fees",
    font=("Times New Roman", 11),
    bg="#17365d",
    fg="#dce8f7"
).pack()

main = tk.Frame(root, bg="#eaf1f8")
main.pack(fill="both", expand=True, padx=18, pady=10)

left_panel = tk.Frame(
    main, bg="white", bd=1, relief="solid"
)
left_panel.pack(side="left", fill="y", padx=(0, 16), ipadx=12)

tk.Label(
    left_panel,
    text="CAR DETAILS",
    font=("Times New Roman", 15, "bold"),
    bg="white",
    fg="#17365d"
).pack(anchor="w", padx=16, pady=(8, 5))

def add_field(label_text):
    tk.Label(
        left_panel,
        text=label_text,
        font=("Times New Roman", 11),
        bg="white",
        fg="#26374a"
    ).pack(anchor="w", padx=16, pady=(3, 1))

    entry = tk.Entry(
        left_panel,
        font=("Times New Roman", 12),
        width=27
    )
    entry.pack(anchor="w", padx=16, ipady=3)
    return entry

plate_entry = add_field("Vehicle Plate Number")
owner_entry = add_field("Owner Name")
cc_entry = add_field("Engine Capacity (CC)")
hours_entry = add_field("Parking Hours")
slot_entry = add_field("Parking Slot (1-8)")

cc_entry.bind("<KeyRelease>", calculate)
hours_entry.bind("<KeyRelease>", calculate)

price_label = tk.Label(
    left_panel,
    text="Estimated Fee: Rs. 0",
    font=("Times New Roman", 12, "bold"),
    bg="#e8f1fc",
    fg="#17365d",
    padx=10,
    pady=9
)
price_label.pack(fill="x", padx=16, pady=7)

button_frame = tk.Frame(left_panel, bg="white")
button_frame.pack(fill="x", padx=16, pady=(2, 10))

tk.Button(
    button_frame,
    text="PARK CAR",
    command=park_car,
    font=("Times New Roman", 11, "bold"),
    bg="#2463a6",
    fg="white",
    relief="flat",
    cursor="hand2",
    pady=6
).pack(fill="x", pady=(0, 8))

tk.Button(
    button_frame,
    text="REMOVE CAR",
    command=remove_car,
    font=("Times New Roman", 11, "bold"),
    bg="#d9534f",
    fg="white",
    relief="flat",
    cursor="hand2",
    pady=6
).pack(fill="x")

right_panel = tk.Frame(
    main, bg="white", bd=1, relief="solid"
)
right_panel.pack(side="left", fill="both", expand=True)

tk.Label(
    right_panel,
    text="PARKING AREA",
    font=("Times New Roman", 15, "bold"),
    bg="white",
    fg="#17365d"
).pack(pady=(15, 4))

tk.Label(
    right_panel,
    text="Green = Available    Red = Occupied",
    font=("Times New Roman", 10),
    bg="white",
    fg="#526579"
).pack(pady=(0, 12))

slots_grid = tk.Frame(right_panel, bg="white")
slots_grid.pack(fill="both", expand=True, padx=18, pady=(0, 18))

slot_buttons = {}

for number in range(1, 9):
    row = (number - 1) // 2
    col = (number - 1) % 2

    button = tk.Button(
        slots_grid,
        text=f"SLOT {number}\nAVAILABLE",
        command=lambda n=number: select_slot(n),
        font=("Times New Roman", 12, "bold"),
        bg="#39a96b",
        fg="white",
        relief="flat",
        cursor="hand2",
        width=15,
        height=4
    )
    button.grid(
        row=row, column=col,
        padx=10, pady=10, sticky="nsew"
    )
    slot_buttons[number] = button

for row in range(4):
    slots_grid.grid_rowconfigure(row, weight=1)

for col in range(2):
    slots_grid.grid_columnconfigure(col, weight=1)

tk.Label(
    root,
    text="Parking charges are sample rates.",
    font=("Times New Roman", 9),
    bg="#eaf1f8",
    fg="#526579"
).pack(pady=(0, 5))

root.mainloop()
