import os
import fitz  # PyMuPDF
import tkinter as tk
from tkinter import filedialog, messagebox

# --- CONFIGURATION & THEME ---
THEME = {
    "bg": "#121212", "fg": "#FFD700", "entry_bg": "#2A2A2A", 
    "entry_fg": "#FFFFFF", "cursor": "#FFFFFF", "btn_bg": "#C5A000",
    "btn_fg": "#121212", "active_bg": "#FFD700",
    "font_main": ("Times New Roman", 11),
    "font_bold": ("Times New Roman", 12, "bold"),
    "font_header": ("Times New Roman", 18, "bold")
}

# --- LOGIC: PRECISION CLEANING ---
def clean_text_for_pdf(text):
    """Normalizes academic typography to prevent encoding errors."""
    replacements = {
        '\u2013': '-', '\u2014': '-', '\u2018': "'", '\u2019': "'",
        '\u201c': '"', '\u201d': '"', '\u2022': '*', '\u2026': '...',
        '\xa0': ' ', '\ufb01': 'fi', '\ufb02': 'fl'
    }
    for search, replace in replacements.items():
        text = text.replace(search, replace)
    return text.encode('latin-1', 'ignore').decode('latin-1')

def reconstruct_precision(input_path, output_path):
    """Rebuilds PDF using exact coordinates and built-in fonts for tiny file size."""
    src_doc = fitz.open(input_path)
    dest_doc = fitz.open() 
    
    for page in src_doc:
        rect = page.rect
        new_page = dest_doc.new_page(width=rect.width, height=rect.height)
        dict_data = page.get_text("dict")
        
        for block in dict_data["blocks"]:
            if block["type"] == 0:
                for line in block["lines"]:
                    for span in line["spans"]:
                        text = clean_text_for_pdf(span["text"])
                        if not text.strip(): continue
                        
                        size = span["size"]
                        origin = span["origin"] 
                        font_meta = span["font"].lower()
                        
                        # Use standard PDF font codes (no embedding = ~22KB size)
                        is_bold = "bold" in font_meta
                        is_italic = "ital" in font_meta or "oblique" in font_meta
                        
                        if is_bold and is_italic: f_name = "hebi"
                        elif is_bold: f_name = "hebo"
                        elif is_italic: f_name = "heit"
                        else: f_name = "helv"
                        
                        new_page.insert_text(origin, text, fontsize=size, fontname=f_name)

    dest_doc.set_metadata({})
    dest_doc.save(output_path, garbage=4, deflate=True, clean=True) 
    src_doc.close()
    dest_doc.close()

# --- GUI INTERFACE ---
def run_app():
    root = tk.Tk()
    root.title("PDF Precision Text Extractor")
    root.geometry("500x480")
    root.configure(bg=THEME["bg"])

    tk.Label(root, text="Precision Content Extractor", font=THEME["font_header"], 
             bg=THEME["bg"], fg=THEME["fg"]).pack(pady=25)

    # 1. Source Selection
    tk.Label(root, text="1. Select Source PDF:", font=THEME["font_bold"], bg=THEME["bg"], fg=THEME["fg"]).pack(anchor="w", padx=45)
    src_var = tk.StringVar()
    src_frame = tk.Frame(root, bg=THEME["bg"])
    src_frame.pack(fill="x", padx=45, pady=5)
    
    tk.Entry(src_frame, textvariable=src_var, font=THEME["font_main"], 
             bg=THEME["entry_bg"], fg=THEME["entry_fg"], insertbackground="#FFF").pack(side="left", expand=True, fill="x")
    
    def browse_src():
        file = filedialog.askopenfilename(filetypes=[("PDF Documents", "*.pdf")])
        if file:
            src_var.set(file)
            base = os.path.basename(file)
            suggested = os.path.join(os.path.dirname(file), base.replace(".pdf", "_CLEAN.pdf"))
            dst_var.set(suggested)

    tk.Button(src_frame, text="Browse", command=browse_src, bg="#333", fg=THEME["fg"]).pack(side="right", padx=5)

    # 2. Destination Selection
    tk.Label(root, text="2. Save Text Only PDF As:", font=THEME["font_bold"], bg=THEME["bg"], fg=THEME["fg"]).pack(anchor="w", padx=45, pady=(20,0))
    dst_var = tk.StringVar()
    dst_frame = tk.Frame(root, bg=THEME["bg"])
    dst_frame.pack(fill="x", padx=45, pady=5)
    
    tk.Entry(dst_frame, textvariable=dst_var, font=THEME["font_main"], 
             bg=THEME["entry_bg"], fg=THEME["entry_fg"], insertbackground="#FFF").pack(side="left", expand=True, fill="x")
    
    def browse_dst():
        current_dst = dst_var.get()
        initial_name = os.path.basename(current_dst) if current_dst else "Cleaned_Report.pdf"
        file = filedialog.asksaveasfilename(
            title="Save Cleaned PDF",
            initialfile=initial_name,
            defaultextension=".pdf",
            filetypes=[("PDF Documents", "*.pdf")]
        )
        if file: dst_var.set(file)

    tk.Button(dst_frame, text="Save As", command=browse_dst, bg="#333", fg=THEME["fg"]).pack(side="right", padx=5)

    # Execution Action
    def execute():
        if not src_var.get() or not dst_var.get():
            messagebox.showwarning("Incomplete", "Please provide source and destination paths.")
            return
        try:
            reconstruct_precision(src_var.get(), dst_var.get())
            messagebox.showinfo("Success", "Precision Rebuild Complete!\nCleaned PDF is ready for AI.")
        except Exception as e:
            messagebox.showerror("Error", f"Process Failed: {str(e)}")

    tk.Button(root, text="START PRECISION RECONSTRUCT", font=THEME["font_bold"], 
              bg=THEME["btn_bg"], fg=THEME["btn_fg"], activebackground=THEME["active_bg"],
              command=execute, pady=12).pack(pady=45, fill="x", padx=70)

    tk.Label(root, text="Optimized for LLM Ingestion | S Adithya", font=("Times New Roman", 8, "italic"), 
             bg=THEME["bg"], fg="#555555").pack(side="bottom", pady=10)

    root.mainloop()

if __name__ == "__main__":
    run_app()