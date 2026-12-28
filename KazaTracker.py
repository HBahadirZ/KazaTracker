import json
import os
import tkinter as tk
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("kaza_data.json")

remaining_salahs = {
    "Fajr": 0,
    "Dhuhr": 0,
    "Asr": 0,
    "Maghrib": 0,
    "Isha": 0
}

def load_counts():
    """Restore the counts saved by an earlier run."""
    try:
        saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        remaining_salahs.update({salah: max(0, int(saved[salah])) for salah in remaining_salahs})
    except FileNotFoundError:
        pass
    except (ValueError, KeyError, TypeError, OSError):
        # Keep the unreadable file, so the counts in it are not overwritten
        try:
            os.replace(DATA_FILE, DATA_FILE.with_suffix(".bad.json"))
        except OSError:
            pass

def save_counts():
    # Write to a second file first, so a crash cannot leave a half-written one
    temp_file = DATA_FILE.with_suffix(".tmp")
    temp_file.write_text(json.dumps(remaining_salahs), encoding="utf-8")
    os.replace(temp_file, DATA_FILE)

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
    try:
        num_days = int(days_entry.get())
    except ValueError:
        num_days = -1
    if num_days < 0:
        message_label.config(text="Please enter a whole number.")
        return
    message_label.config(text="")
    for salah in remaining_salahs:
        calculate_remaining_salahs(salah, num_days)
    
    save_counts()
    update_remaining_labels()

def decrease_salah_count():
    selected_salah = salah_var.get()
    if not selected_salah:
        return
    if remaining_salahs[selected_salah] > 0:
        remaining_salahs[selected_salah] -= 1
        save_counts()
        update_remaining_labels()

def update_remaining_labels():
    for salah, count in remaining_salahs.items():
        remaining_label = remaining_labels[salah]
        remaining_label.config(text=f"Remaining {salah} Salahs: {count}")

load_counts()

window = tk.Tk()
window.title("Kaza Salah Tracker")

instructions_label = tk.Label(window, text="Select the duration and number of kaza salah days:")
instructions_label.pack()

duration_var = tk.StringVar(window, "Day")
duration_options = ["Year", "Month", "Week", "Day"]
duration_dropdown = tk.OptionMenu(window, duration_var, *duration_options)
duration_dropdown.pack()

days_entry = tk.Entry(window)
days_entry.pack()

message_label = tk.Label(window, text="")
message_label.pack()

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
