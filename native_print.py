import tkinter as tk
from tkinter import filedialog, messagebox
import os
import tempfile
import time
import fitz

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
            doc = fitz.open(path)
            
            # create a new temporary PDF containing only the first page
            temp_doc = fitz.open()
            temp_doc.insert_pdf(doc, from_page=0, to_page=0)
            
            # save to a temporary file
            fd, temp_path = tempfile.mkstemp(suffix=".pdf")
            os.close(fd) # close file descriptor to allow writing
            
            temp_doc.save(temp_path)
            temp_doc.close()
            doc.close()
            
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