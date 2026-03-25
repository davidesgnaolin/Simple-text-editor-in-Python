# Python Text Editor (Tkinter)

Un editor di testo leggero e funzionale sviluppato in Python. Questo progetto nasce per riprendere quelli che sono i fondamenti di Python e le basi della la gestione delle interfacce grafiche (GUI).

## Funzionalità
* Area di testo con font statico di grandi dimensioni (20px).
* Possibilità di switch tra Helvetica e Courier con logica di selezione esclusiva.
* Possibilità di salvare il file sfruttando le finestre di dialogo native dell'OS.

## Screenshots
![Schermata dell'Editor](screenshot.png)

## Requisiti e Setup
Il progetto è stato testato su **macOS** con **Python 3.13** su **Visual Studio Code**.

1. Installare le dipendenze grafiche (necessario su **macOS**):
   brew install tcl-tk python-tk@3.13
2. Selezionare all'interno di VSC l'interprete:

    Command + Shift + P
    Select interpreter
    Python 3.13.2 (homebrew)

3. In alternativa, senza utilizzare VSC, è possibile far girare il codice attraverso il terminale con il comando:

    python3.13 TextEditor.py