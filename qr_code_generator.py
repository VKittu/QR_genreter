import qrcode
from PIL import Image
from tkinter import *
from tkinter import messagebox, colorchooser
import os

# Create output folder
output_folder = "generated_qrcodes"
os.makedirs(output_folder, exist_ok=True)

# Default colors
fg_color = "black"
bg_color = "white"

# Function to choose foreground color
def choose_fg_color():
    global fg_color
    fg_color = colorchooser.askcolor()[1]

# Function to choose background color
def choose_bg_color():
    global bg_color
    bg_color = colorchooser.askcolor()[1]

# Function to generate QR code with optional logo
def generate_qr():
    data = entry_data.get()
    filename = entry_filename.get()

    if not data or not filename:
        messagebox.showwarning("Input Error", "Both fields are required!")
        return

    # Generate QR code
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fg_color, back_color=bg_color).convert('RGB')

    # Add logo (if available)
    logo_path = "qr_logo.png"
    if os.path.exists(logo_path):
        logo = Image.open(logo_path)
        basewidth = 60  # Resize logo
        wpercent = (basewidth / float(logo.size[0]))
        hsize = int((float(logo.size[1]) * float(wpercent)))
        logo = logo.resize((basewidth, hsize), Image.ANTIALIAS)

        pos = (
            (img.size[0] - logo.size[0]) // 2,
            (img.size[1] - logo.size[1]) // 2
        )
        img.paste(logo, pos)

    save_path = os.path.join(output_folder, f"{filename}.png")
    img.save(save_path)
    messagebox.showinfo("Success", f"QR Code saved as:\n{save_path}")

# GUI setup
root = Tk()
root.title("🔲 Advanced QR Code Generator")
root.geometry("450x400")
root.config(bg="#f0f0f0")

Label(root, text="QR Code Generator", font=("Helvetica", 18, "bold"), bg="#f0f0f0").pack(pady=10)

Label(root, text="Enter Text or URL:", bg="#f0f0f0").pack()
entry_data = Entry(root, width=40)
entry_data.pack(pady=5)

Label(root, text="Enter Filename:", bg="#f0f0f0").pack()
entry_filename = Entry(root, width=40)
entry_filename.pack(pady=5)

# Color buttons
Button(root, text="Choose Foreground Color", command=choose_fg_color, bg="#dddddd").pack(pady=5)
Button(root, text="Choose Background Color", command=choose_bg_color, bg="#dddddd").pack(pady=5)

# Generate button
Button(root, text="Generate QR Code", command=generate_qr, bg="#4CAF50", fg="white", font=("Helvetica", 12)).pack(pady=20)

root.mainloop()
