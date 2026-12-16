import tkinter as tk
from ui import KeyActivatorUI

def main():
    root = tk.Tk()
    app = KeyActivatorUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
