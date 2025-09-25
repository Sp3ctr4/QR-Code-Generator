import tkinter as tk
from tkinter import filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
import os

class QRCodeGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
        self.root.geometry("500x600")
        
        # Variables
        self.data_var = tk.StringVar()
        self.filename_var = tk.StringVar(value="qrcode")
        self.filepath_var = tk.StringVar()
        
        # Create widgets
        self.create_widgets()
        
    def create_widgets(self):
        # Input Frame
        input_frame = tk.LabelFrame(self.root, text="QR Code Data", padx=10, pady=10)
        input_frame.pack(pady=10, padx=10, fill="x")
        
        tk.Label(input_frame, text="Enter text/URL:").grid(row=0, column=0, sticky="w")
        self.data_entry = tk.Entry(input_frame, textvariable=self.data_var, width=40)
        self.data_entry.grid(row=1, column=0, columnspan=2, pady=5, sticky="we")
        
        # Settings Frame
        settings_frame = tk.LabelFrame(self.root, text="Settings", padx=10, pady=10)
        settings_frame.pack(pady=10, padx=10, fill="x")
        
        tk.Label(settings_frame, text="File name:").grid(row=0, column=0, sticky="w")
        self.filename_entry = tk.Entry(settings_frame, textvariable=self.filename_var, width=30)
        self.filename_entry.grid(row=0, column=1, pady=5, sticky="we")
        
        tk.Label(settings_frame, text="Save location:").grid(row=1, column=0, sticky="w")
        self.filepath_entry = tk.Entry(settings_frame, textvariable=self.filepath_var, width=30)
        self.filepath_entry.grid(row=1, column=1, pady=5, sticky="we")
        tk.Button(settings_frame, text="Browse", command=self.browse_location).grid(row=1, column=2, padx=5)
        
        # Buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Generate QR Code", command=self.generate_qr, bg="#4CAF50", fg="white").pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear", command=self.clear_fields, bg="#f44336", fg="white").pack(side="left", padx=5)
        
        # Preview Frame
        self.preview_frame = tk.LabelFrame(self.root, text="QR Code Preview", padx=10, pady=10)
        self.preview_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        self.qr_label = tk.Label(self.preview_frame, text="QR Code will appear here")
        self.qr_label.pack(pady=20)
        
    def browse_location(self):
        folder = filedialog.askdirectory()
        if folder:
            self.filepath_var.set(folder)
    
    def generate_qr(self):
        data = self.data_var.get()
        filename = self.filename_var.get()
        filepath = self.filepath_var.get()
        
        if not data:
            messagebox.showerror("Error", "Please enter text or URL to encode")
            return
            
        if not filename:
            messagebox.showerror("Error", "Please enter a file name")
            return
            
        try:
            # Create QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=20,
                border=4,
            )
            qr.add_data(data)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color="BLACK", back_color="WHITE")
            
            # Update preview
            self.update_preview(img)
            
            # Save the image if path is specified
            if filepath:
                if not os.path.exists(filepath):
                    os.makedirs(filepath)
                full_path = os.path.join(filepath, f"{filename}.png")
                img.save(full_path)
                messagebox.showinfo("Success", f"QR Code saved to:\n{full_path}")
            else:
                messagebox.showinfo("Success", "QR Code generated successfully!")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def update_preview(self, img):
        # Convert PIL Image to PhotoImage for Tkinter
        img = img.resize((200, 200), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        
        # Update the label
        self.qr_label.config(image=photo)
        self.qr_label.image = photo  # Keep a reference
    
    def clear_fields(self):
        self.data_var.set("")
        self.filename_var.set("qrcode")
        self.filepath_var.set("")
        self.qr_label.config(image="", text="QR Code will appear here")
        self.qr_label.image = None

if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeGenerator(root)
    root.mainloop()
