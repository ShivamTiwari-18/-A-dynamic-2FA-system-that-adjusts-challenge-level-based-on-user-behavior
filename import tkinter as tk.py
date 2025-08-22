import tkinter as tk
from tkinter import messagebox
import random
import datetime

# Simulated known values
KNOWN_LOCATIONS = ["India", "USA"]
KNOWN_DEVICES = ["Laptop", "Phone"]
KNOWN_IPS = ["192.168.1.1", "10.0.0.2"]
TYPICAL_HOURS = range(8, 22)  # 8 AM to 10 PM

# OTP store
otp_code = None

def calculate_risk(location, time, device, ip):
    risk = 0
    if location not in KNOWN_LOCATIONS:
        risk += 2
    if int(time) not in TYPICAL_HOURS:
        risk += 1
    if device not in KNOWN_DEVICES:
        risk += 2
    if ip not in KNOWN_IPS:
        risk += 3
    return risk

def send_otp():
    global otp_code
    otp_code = str(random.randint(100000, 999999))
    messagebox.showinfo("OTP Sent", f"Your OTP is: {otp_code}")

def verify_otp(user_input):
    if user_input == otp_code:
        messagebox.showinfo("Success", "OTP Verified. Access Granted.")
    else:
        messagebox.showerror("Error", "Incorrect OTP. Access Denied.")

def manual_approval():
    messagebox.showinfo("Manual Approval", "Biometric/Manual approval required.\nAccess granted after verification.")

def handle_login():
    username = entry_username.get()
    location = entry_location.get()
    time = entry_time.get()
    device = entry_device.get()
    ip = entry_ip.get()

    if not all([username, location, time, device, ip]):
        messagebox.showerror("Error", "Please fill all fields.")
        return

    risk_score = calculate_risk(location, time, device, ip)

    if risk_score <= 2:
        messagebox.showinfo("Login Success", "Low risk login. No 2FA required.")
    elif risk_score <= 5:
        send_otp()
        otp_window = tk.Toplevel(root)
        otp_window.title("Enter OTP")
        tk.Label(otp_window, text="Enter OTP:").pack()
        otp_entry = tk.Entry(otp_window)
        otp_entry.pack()
        tk.Button(otp_window, text="Verify", command=lambda: verify_otp(otp_entry.get())).pack()
    else:
        manual_approval()

# GUI Setup
root = tk.Tk()
root.title("Dynamic 2FA Login System")

tk.Label(root, text="Username").grid(row=0, column=0)
entry_username = tk.Entry(root)
entry_username.grid(row=0, column=1)

tk.Label(root, text="Location").grid(row=1, column=0)
entry_location = tk.Entry(root)
entry_location.grid(row=1, column=1)

tk.Label(root, text="Time (Hour 0–23)").grid(row=2, column=0)
entry_time = tk.Entry(root)
entry_time.grid(row=2, column=1)

tk.Label(root, text="Device").grid(row=3, column=0)
entry_device = tk.Entry(root)
entry_device.grid(row=3, column=1)

tk.Label(root, text="IP Address").grid(row=4, column=0)
entry_ip = tk.Entry(root)
entry_ip.grid(row=4, column=1)

tk.Button(root, text="Login", command=handle_login).grid(row=5, column=0, columnspan=2)

root.mainloop()