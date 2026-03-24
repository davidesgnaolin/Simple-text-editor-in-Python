# 📝 Python Text Editor (Tkinter)

Un editor di testo leggero e funzionale sviluppato in Python. Questo progetto nasce per esplorare la gestione delle interfacce grafiche (GUI) e la manipolazione dei file nel sistema operativo.

## ✨ Funzionalità
* Area di testo con font statico di grandi dimensioni (20px) per una migliore leggibilità.
* Possibilità di switch tra Helvetica e Courier con logica di selezione esclusiva.
* Integrazione con le finestre di dialogo native del sistema operativo per il salvataggio dei file.
* Layout bloccato a 800x600 per evitare glitch visivi durante il cambio dei font.

## 📸 Anteprima
![Schermata dell'Editor](screenshot.png)

## 🛠️ Requisiti e Setup
Il progetto è stato testato su **macOS** con **Python 3.13** su **Visual Studio Code**.

1. Installare le dipendenze grafiche (necessario su **MacOS**):
   brew install tcl-tk python-tk@3.13

2. Selezionare all'interno di **VSC** l'interprete:
    1. Command+Shift+P
    2. Select interpreter
    3. Python 3.13.2 (homebrew) 

3. In alternativa, senza utilizzare **VSC**, è possibile far girare il codice attracerso il terminale con il comando:
    python 3.13 TextEditor.py




   