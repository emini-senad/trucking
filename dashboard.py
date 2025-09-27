# dashboard.py

from fleet import Truck, Trailer
import tkinter as tk
from tkinter import ttk

def open_dashboard():
    root = tk.Tk()
    root.title("Trucking Dashboard")
    root.geometry("950x700")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill='both')

    # --- Truck Tab ---
    truck_tab = ttk.Frame(notebook)
    notebook.add(truck_tab, text="Trucks")

    ttk.Label(truck_tab, text="Truck ID (Plate)").pack()
    truck_id_entry = ttk.Entry(truck_tab)
    truck_id_entry.pack()

    ttk.Label(truck_tab, text="Brand").pack()
    brand_entry = ttk.Entry(truck_tab)
    brand_entry.pack()

    ttk.Label(truck_tab, text="Model").pack()
    model_entry = ttk.Entry(truck_tab)
    model_entry.pack()

    ttk.Label(truck_tab, text="Driver Name").pack()
    driver_entry = ttk.Entry(truck_tab)
    driver_entry.pack()

    truck_result_label = ttk.Label(truck_tab, text="", font=("Helvetica", 12))
    truck_result_label.pack(pady=10)

    def save_truck():
        truck_id = truck_id_entry.get()
        brand = brand_entry.get()
        model = model_entry.get()
        driver = driver_entry.get()

        truck = Truck(truck_id, brand, model, driver)

        with open("fleet_trucks.txt", "a") as file:
            file.write(f"{truck.truck_id},{truck.brand},{truck.model},{truck.driver_name}\n")

        truck_result_label.config(text=f"Saved Truck: {truck}")
        load_trucks()
        load_assignment_data()  # refresh assignments tab

    ttk.Button(truck_tab, text="Save Truck", command=save_truck).pack(pady=10)

    truck_table = ttk.Treeview(truck_tab, columns=("ID", "Brand", "Model", "Driver"), show="headings")
    for col in ("ID", "Brand", "Model", "Driver"):
        truck_table.heading(col, text=col)
        truck_table.column(col, width=180)
    truck_table.pack(pady=10, fill="x")

    def load_trucks():
        for row in truck_table.get_children():
            truck_table.delete(row)
        try:
            with open("fleet_trucks.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 4:
                        truck_table.insert("", "end", values=parts)
        except FileNotFoundError:
            truck_result_label.config(text="No truck data found.")

    ttk.Button(truck_tab, text="View All Trucks", command=load_trucks).pack(pady=5)

    # --- Trailer Tab ---
    trailer_tab = ttk.Frame(notebook)
    notebook.add(trailer_tab, text="Trailers")

    ttk.Label(trailer_tab, text="Trailer ID (Plate)").pack()
    trailer_id_entry = ttk.Entry(trailer_tab)
    trailer_id_entry.pack()

    ttk.Label(trailer_tab, text="Trailer Type").pack()
    trailer_type_entry = ttk.Entry(trailer_tab)
    trailer_type_entry.pack()

    ttk.Label(trailer_tab, text="Capacity (tons)").pack()
    capacity_entry = ttk.Entry(trailer_tab)
    capacity_entry.pack()

    trailer_result_label = ttk.Label(trailer_tab, text="", font=("Helvetica", 12))
    trailer_result_label.pack(pady=10)

    def save_trailer():
        trailer_id = trailer_id_entry.get()
        trailer_type = trailer_type_entry.get()
        capacity = capacity_entry.get()

        try:
            capacity_tons = float(capacity)
        except ValueError:
            trailer_result_label.config(text="Error: Capacity must be a number.")
            return

        trailer = Trailer(trailer_id, trailer_type, capacity_tons)

        with open("fleet_trailers.txt", "a") as file:
            file.write(f"{trailer.trailer_id},{trailer.type},{trailer.capacity_tons}\n")

        trailer_result_label.config(text=f"Saved Trailer: {trailer}")
        load_trailers()
        load_assignment_data()  # refresh assignments tab

    ttk.Button(trailer_tab, text="Save Trailer", command=save_trailer).pack(pady=10)

    trailer_table = ttk.Treeview(trailer_tab, columns=("ID", "Type", "Capacity"), show="headings")
    for col in ("ID", "Type", "Capacity"):
        trailer_table.heading(col, text=col)
        trailer_table.column(col, width=180)
    trailer_table.pack(pady=10, fill="x")

    def load_trailers():
        for row in trailer_table.get_children():
            trailer_table.delete(row)
        try:
            with open("fleet_trailers.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        trailer_table.insert("", "end", values=parts)
        except FileNotFoundError:
            trailer_result_label.config(text="No trailer data found.")

    ttk.Button(trailer_tab, text="View All Trailers", command=load_trailers).pack(pady=5)

    # --- Driver Tab ---
    driver_tab = ttk.Frame(notebook)
    notebook.add(driver_tab, text="Drivers")

    ttk.Label(driver_tab, text="Driver Name").pack()
    driver_name_entry = ttk.Entry(driver_tab)
    driver_name_entry.pack()

    ttk.Label(driver_tab, text="License Number").pack()
    license_entry = ttk.Entry(driver_tab)
    license_entry.pack()

    ttk.Label(driver_tab, text="Contact Info").pack()
    contact_entry = ttk.Entry(driver_tab)
    contact_entry.pack()

    driver_result_label = ttk.Label(driver_tab, text="", font=("Helvetica", 12))
    driver_result_label.pack(pady=10)

    def save_driver():
        name = driver_name_entry.get()
        license = license_entry.get()
        contact = contact_entry.get()

        with open("fleet_drivers.txt", "a") as file:
            file.write(f"{name},{license},{contact}\n")

        driver_result_label.config(text=f"Saved Driver: {name}")
        load_drivers()
        load_assignment_data()  # refresh assignments tab

    ttk.Button(driver_tab, text="Save Driver", command=save_driver).pack(pady=10)

    driver_table = ttk.Treeview(driver_tab, columns=("Name", "License", "Contact"), show="headings")
    for col in ("Name", "License", "Contact"):
        driver_table.heading(col, text=col)
        driver_table.column(col, width=180)
    driver_table.pack(pady=10, fill="x")

    def load_drivers():
        for row in driver_table.get_children():
            driver_table.delete(row)
        try:
            with open("fleet_drivers.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        driver_table.insert("", "end", values=parts)
        except FileNotFoundError:
            driver_result_label.config(text="No driver data found.")

    ttk.Button(driver_tab, text="View All Drivers", command=load_drivers).pack(pady=5)

    # --- Assignments Tab ---
    assignment_tab = ttk.Frame(notebook)
    notebook.add(assignment_tab, text="Assignments")

    ttk.Label(assignment_tab, text="Select Truck").pack()
    truck_combo = ttk.Combobox(assignment_tab, state="readonly")
    truck_combo.pack()

    ttk.Label(assignment_tab, text="Select Trailer").pack()
    trailer_combo = ttk.Combobox(assignment_tab, state="readonly")
    trailer_combo.pack()

    ttk.Label(assignment_tab, text="Select Driver(s)").pack()
    driver_listbox = tk.Listbox(assignment_tab, selectmode="multiple", height=6)
    driver_listbox.pack()

    assignment_result_label = ttk.Label(assignment_tab, text="", font=("Helvetica", 12))
    assignment_result_label.pack(pady=10)

    assignment_table = ttk.Treeview(assignment_tab, columns=("Truck", "Trailer", "Drivers"), show="headings")
    for col in ("Truck", "Trailer", "Drivers"):
        assignment_table.heading(col, text=col)
        assignment_table.column(col, width=260)
    assignment_table.pack(pady=10, fill="x")

    def load_assignment_data():
        # Trucks
        try:
            with open("fleet_trucks.txt", "r") as file:
                trucks = [line.strip().split(",")[0] for line in file if line.strip()]
                truck_combo["values"] = trucks
        except FileNotFoundError:
            truck_combo["values"] = []

        # Trailers
        try:
            with open("fleet_trailers.txt", "r") as file:
                trailers = [line.strip().split(",")[0] for line in file if line.strip()]
                trailer_combo["values"] = trailers
        except FileNotFoundError:
            trailer_combo["values"] = []

        # Drivers
        driver_listbox.delete(0, tk.END)
        try:
            with open("fleet_drivers.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if parts and parts[0]:
                        driver_listbox.insert(tk.END, parts[0])
        except FileNotFoundError:
            # No drivers yet
            pass

    def save_assignment():
        truck = truck_combo.get()
        trailer = trailer_combo.get()
        selected_indices = driver_listbox.curselection()
        drivers = [driver_listbox.get(i) for i in selected_indices]

        if not truck or not trailer or not drivers:
            assignment_result_label.config(text="Error: Select truck, trailer, and at least one driver.")
            return

        with open("fleet_assignments.txt", "a") as file:
            file.write(f"{truck},{trailer},{'|'.join(drivers)}\n")

        assignment_result_label.config(
            text=f"Assigned Truck {truck} with Trailer {trailer} to Drivers: {', '.join(drivers)}"
        )
        load_assignments()

    ttk.Button(assignment_tab, text="Save Assignment", command=save_assignment).pack(pady=10)

    def load_assignments():
        for row in assignment_table.get_children():
            assignment_table.delete(row)
        try:
            with open("fleet_assignments.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        truck, trailer, drivers = parts
                        assignment_table.insert("", "end", values=(truck, trailer, drivers.replace("|", ", ")))
        except FileNotFoundError:
            assignment_result_label.config(text="No assignments found.")

    ttk.Button(assignment_tab, text="View All Assignments", command=load_assignments).pack(pady=5)

    # Populate assignment dropdowns/listbox on open
    load_assignment_data()

    root.mainloop()