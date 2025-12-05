from JoystickController import JoystickController
from JoystickGUI import JoystickGUI
from tkinter import *

class App:
    def __init__(self):
        self.controller = JoystickController()
        self.window = Tk()
        self.gui = JoystickGUI(self.window, self.controller)
        self.controller.connect()
        self.controller.start_reading_thread()

    def run(self):
        self.window.mainloop()

app = App()
app.run()