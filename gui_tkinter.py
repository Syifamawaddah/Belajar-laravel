import tkinter as tk
from tkinter import font

def display_text():
    text = entry.get()
    output_label.config(text=f"Teks yang diketik: {text}")

# Create main window
root = tk.Tk()
root.title("GUI Tkinter - Input dan Display Teks")
root.geometry("400x250")
root.configure(bg="#f0f0f0")

# Custom font
custom_font = font.Font(family="Helvetica", size=12)

# Input label
input_label = tk.Label(root, text="Masukkan teks:", bg="#f0f0f0", font=custom_font)
input_label.pack(pady=10)

# Entry for input
entry = tk.Entry(root, width=30, font=custom_font, borderwidth=2, relief="solid")
entry.pack(pady=5)

# Button to display text
button = tk.Button(root, text="Tampilkan Teks", command=display_text, bg="#4CAF50", fg="white", font=custom_font, borderwidth=0, padx=20, pady=10)
button.pack(pady=10)

# Label to display output
output_label = tk.Label(root, text="", bg="#f0f0f0", font=custom_font, fg="#333")
output_label.pack(pady=10)

# Run the application
root.mainloop()
