import tkinter as tk
from tkinter import filedialog, messagebox
import os
import tempfile
import time
from pypdf import PdfReader, PdfWriter

def select_and_print():
    
    downloads_path = os.path.join(os.environ['USERPROFILE'], 'Downloads')
    
    file_paths = filedialog.askopenfilenames(
        title="Select PDF Files",
        initialdir=downloads_path,
        filetypes=[("PDF Files", "*.pdf")]
    )
    
    if not file_paths:
        return
        
    success_count = 0
    total_count = len(file_paths)
    
    for path in file_paths:
        try:
            # get first page
            reader = PdfReader(path)
            writer = PdfWriter()
            writer.add_page(reader.pages[0])
            
            # save to a temporary file
            fd, temp_path = tempfile.mkstemp(suffix=".pdf")
            with os.fdopen(fd, 'wb') as f:
                writer.write(f)
            
            # trigger the system's default PDF print handler
            os.startfile(temp_path, "print")
            
            # brief pause to allow the Windows spooler to register the job
            time.sleep(1)
            
            success_count += 1
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to print {os.path.basename(path)}:\n{str(e)}")
            
    messagebox.showinfo("Done", f"Successfully sent {success_count}/{total_count} files to the printer.")

root = tk.Tk()

# GUI window (deleted)
root.withdraw()

# root.title("First Page Printer")
# root.geometry("300x150")

# btn = tk.Button(root, text="Select PDFs to Print", command=select_and_print, padx=20, pady=10)
# btn.pack(expand=True)

# root.mainloop()

select_and_print()