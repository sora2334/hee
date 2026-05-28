import tkinter as tk

app = tk.Tk()
app.title("LOXOVSKAYA RABOTA BROOOO")
def razmer_geometry():
    app.geometry("800x600")
    app.update_idletasks()
    width = app.winfo_width()
    height = app.winfo_height()
    x = (app.winfo_screenwidth() // 2) - (width // 2)
    y = (app.winfo_screenheight() // 2) - (height // 2)
    app.geometry(f"{width}x{height}+{x}+{y}")
razmer_geometry()










app.mainloop()