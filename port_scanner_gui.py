import socket
import tkinter as tk
from tkinter import scrolledtext
import datetime

def scan_ports():
    target = target_entry.get()
    output_area.delete(1.0, tk.END)

    if not target:
        output_area.insert(tk.END, "Please enter a target IP address.\n", "error")
        return

    output_area.insert(tk.END, f"Scanning Target: {target}\n", "info")
    output_area.insert(tk.END, f"Time Started: {datetime.datetime.now()}\n", "info")
    output_area.insert(tk.END, "-"*50 + "\n", "info")

    for port in range(1, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = s.connect_ex((target, port))
        if result == 0:
            output_area.insert(tk.END, f"Port {port} is OPEN\n", "open")

        s.close()

    output_area.insert(tk.END, "\nScan Completed.\n", "success")


# Main window
root = tk.Tk()
root.title("Cyber Security Port Scanner")
root.geometry("700x500")
root.configure(bg="#0f0f0f")   # Dark background

# Title
title_label = tk.Label(
    root,
    text="CYBER SECURITY PORT SCANNER",
    font=("Consolas", 16, "bold"),
    fg="#00ff00",
    bg="#0f0f0f"
)
title_label.pack(pady=10)

# Target Label
tk.Label(
    root,
    text="Enter Target IP:",
    font=("Consolas", 12),
    fg="white",
    bg="#0f0f0f"
).pack()

# Input field
target_entry = tk.Entry(
    root,
    width=30,
    font=("Consolas", 12),
    bg="black",
    fg="#00ff00",
    insertbackground="white"
)
target_entry.pack(pady=5)

# Scan Button
scan_button = tk.Button(
    root,
    text="START SCAN",
    command=scan_ports,
    font=("Consolas", 12, "bold"),
    bg="#ff0033",
    fg="white",
    activebackground="#990000",
    activeforeground="white"
)
scan_button.pack(pady=10)

# Output area
output_area = scrolledtext.ScrolledText(
    root,
    width=80,
    height=18,
    font=("Consolas", 10),
    bg="black",
    fg="white"
)
output_area.pack(pady=10)

# Tag colors
output_area.tag_config("open", foreground="#00ff00")      # Green
output_area.tag_config("info", foreground="#00bfff")      # Blue
output_area.tag_config("error", foreground="red")         # Red
output_area.tag_config("success", foreground="yellow")    # Yellow

root.mainloop()