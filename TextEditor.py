import sys
from tkinter import *
from tkinter import filedialog

# Controllo veloce della versione di Python in uso
v = sys.version

# Inizializzazione finestra principale dell'editor
root = Tk()
root.title("Editor di testo creato da Davide Sgnaolin")
root.geometry("800x600") # Dimensione fissa iniziale della finestra

# CREO IL CONTENITORE PER I BOTTONI
# Lo mettiamo in basso (bottom)
bottom_frame = Frame(root)
bottom_frame.pack(side=BOTTOM, fill=X)

# LOGICA FONT
# Imposto font_scelto vuoto in modo che non venga preselezionato un font in particolare
font_scelto = StringVar(value="")

def cambia_font():
    nuovo = font_scelto.get()
    text.config(font=(nuovo, 25))

# CREO L'AREA DI TESTO
text = Text(root, font=("Helvetica", 25), undo=True)
text.pack(side=TOP, fill=BOTH, expand=True)

# Funzione per gestire il salvataggio dei file
def saveas():
    t = text.get("1.0", "end-1c")
    savelocation = filedialog.asksaveasfilename()
    if savelocation:
        with open(savelocation, "w+", encoding="utf-8") as file1:
            file1.write(t)

# AGGIUNGO I BOTTONI DENTRO IL FRAME IN BASSO
button = Button(bottom_frame, text="Salva File", command=saveas)
# Pulsante save a destra
button.pack(side=RIGHT, padx=5, pady=5)

font_btn = Menubutton(bottom_frame, text="Cambia Font")
# Pulsante cambia font a sinistra
font_btn.pack(side=LEFT, padx=5, pady=5)

font_btn.menu = Menu(font_btn, tearoff=0) 
font_btn["menu"] = font_btn.menu

font_btn.menu.add_radiobutton(label="Courier", variable=font_scelto, 
                             value="Courier", command=cambia_font)
font_btn.menu.add_radiobutton(label="Helvetica", variable=font_scelto, 
                             value="Helvetica", command=cambia_font)

root.mainloop()

