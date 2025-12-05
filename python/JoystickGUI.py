from tkinter import *
import _tkinter

class JoystickGUI:
    def __init__(self, master, controller):
        self.master = master
        self.controller = controller

        self.master.geometry("900x600")

        # Initialize variables
        self.sensitivityVar = StringVar(value="30")
        self.comVar = StringVar(value="COM3")

        # Initialize components
        self.comLabel = Label(self.master, text="Choose COM Port:")
        self.comEntry = Entry(self.master, textvariable=self.comVar)
        self.sensitivityLabel = Label(self.master, text="Choose Sensitivity:")
        self.sensitivitySBox = Entry(self.master, textvariable=self.sensitivityVar)

        # Layout components
        self.comLabel.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.comEntry.grid(row=0, column=1, padx=0, pady=10, sticky="w")
        self.sensitivityLabel.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.sensitivitySBox.grid(row=1, column=1, padx=0, pady=10, sticky="w")

        # Add functionality
        self.sensitivityVar.trace_add("write", self.onSensitivityChange)
        self.comVar.trace_add("write", self.onComChange)

    def onSensitivityChange(self, *args):
        try:
            if self.sensitivityVar.get() == "":
                return
            self.controller.sensitivity = float(self.sensitivityVar.get())
        except ValueError:
            print("Value error!")
        except _tkinter.TclError as e:
            print(f"_tkinter error: {e}")

    def onComChange(self, *args):
        try:
            self.controller.com_port = self.comVar.get()
        except ValueError:
            print("Value error!")
        except _tkinter.TclError as e:
            print(f"_tkinter error: {e}")