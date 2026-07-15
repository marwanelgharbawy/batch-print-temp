import tkinter as tk
from tkinter import filedialog, messagebox
import os
import win32print
import win32ui
from PIL import Image, ImageWin
import fitz  # PyMuPDF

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
    printer_name = win32print.GetDefaultPrinter()
    
    for path in file_paths:
        try:
            # get first page
            doc = fitz.open(path)
            page = doc.load_page(0)
            
            # render page to an image at 300 DPI (alpha=False ensures a white background)
            pix = page.get_pixmap(dpi=300, alpha=False)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            
            # prepare Windows printer Device Context (DC)
            hDC = win32ui.CreateDC()
            hDC.CreatePrinterDC(printer_name)
            
            # get printer DPI to ensure 1:1 scaling
            printer_dpi_x = hDC.GetDeviceCaps(88) # LOGPIXELSX
            printer_dpi_y = hDC.GetDeviceCaps(90) # LOGPIXELSY
            
            # convert the 300 DPI image to the printer's native resolution
            img_width, img_height = img.size
            scale_x = printer_dpi_x / 300
            scale_y = printer_dpi_y / 300
            
            # scale image to printer's DPI
            target_width = int(img_width * scale_x)
            target_height = int(img_height * scale_y)
            img_resized = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
            
            # convert to a Device Independent Bitmap (DIB) for printing
            # DIB is a format that Windows can use to send images to the printer
            dib = ImageWin.Dib(img_resized)
            
            # execute print job
            hDC.StartDoc(f'Print_{os.path.basename(path)}')
            hDC.StartPage()
            
            # hardware margin offsets to prevent the printer from shifting the image
            offset_x = hDC.GetDeviceCaps(112) # PHYSICALOFFSETX
            offset_y = hDC.GetDeviceCaps(113) # PHYSICALOFFSETY
            
            # start at absolute (0,0) by countering the hardware margins
            dib.draw(hDC.GetHandleOutput(), 
                     (-offset_x, 
                      -offset_y, 
                      target_width - offset_x, 
                      target_height - offset_y))
            
            hDC.EndPage()
            hDC.EndDoc()
            hDC.DeleteDC()
            doc.close()
            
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