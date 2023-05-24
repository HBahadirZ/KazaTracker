import tkinter as tk

remaining_salahs = {
    "Fajr": 0,
    "Dhuhr": 0,
    "Asr": 0,
    "Maghrib": 0,
    "Isha": 0
}

def calculate_remaining_salahs(selected_salah, num_days):
    if duration_var.get() == "Year":
        if selected_salah == "Fajr":
            num_days *= 365
        elif selected_salah == "Dhuhr":
            num_days *= 365
        elif selected_salah == "Asr":
            num_days *= 365
        elif selected_salah == "Maghrib":
            num_days *= 365
        elif selected_salah == "Isha":
            num_days *= 365
    elif duration_var.get() == "Month":
        num_days *= 30
    elif duration_var.get() == "Week":
        num_days *= 7

    remaining_salahs[selected_salah] = num_days  # Set remaining salahs count for selected salah

def update_home_page():
    num_days = int(days_entry.get())
    for salah in remaining_salahs:
        calculate_remaining_salahs(salah, num_days)
    
    update_remaining_labels()

def decrease_salah_count():
    selected_salah = salah_var.get()
    if remaining_salahs[selected_salah] > 0:
        remaining_salahs[selected_salah] -= 1
        update_remaining_labels()

def update_remaining_labels():
    for salah, count in remaining_salahs.items():
        remaining_label = remaining_labels[salah]
        remaining_label.config(text=f"Remaining {salah} Salahs: {count}")

window = tk.Tk()
window.title("Kaza Salah Tracker")

instructions_label = tk.Label(window, text="Select the duration and number of kaza salah days:")
instructions_label.pack()

duration_var = tk.StringVar(window)
duration_options = ["Year", "Month", "Week", "Day"]
duration_dropdown = tk.OptionMenu(window, duration_var, *duration_options)
duration_dropdown.pack()

days_entry = tk.Entry(window)
days_entry.pack()

submit_button = tk.Button(window, text="Submit", command=update_home_page)
submit_button.pack()

salah_var = tk.StringVar(window)
salah_options = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]
salah_dropdown = tk.OptionMenu(window, salah_var, *salah_options)
salah_dropdown.pack()

remaining_labels = {}
for salah in salah_options:
    remaining_labels[salah] = tk.Label(window, text=f"Remaining {salah} Salahs: {remaining_salahs[salah]}")
    remaining_labels[salah].pack()

decrease_button = tk.Button(window, text="Decrease", command=decrease_salah_count)
decrease_button.pack()

window.mainloop()
