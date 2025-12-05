import serial
import pyautogui
import ctypes
import threading

class JoystickController:
    def __init__(self, com_port="COM3", sensitivity=30.0):
        self.com_port = com_port
        self.sensitivity = sensitivity
        self.values = [0.0, 0.0]
        self.buttonPressed = False
        self.lastPressed = False
        self.ser = None
        self.connection_established = False

    def smoothingFunction(self, arg):
        return arg * arg * arg

    def scaleAndWriteValuesToFloats(self, byteValues):
        for i in range(2):
            self.values[i] = byteValues[i] / 4095 * 2 - 1
            if abs(self.values[i]) < 0.1:
                self.values[i] = 0
            else:
                self.values[i] = self.smoothingFunction(self.values[i])
            self.values[i] = round(self.values[i], 2)

    def checkIfButtonPressed(self, byteValues):
        return byteValues[2] == 1

    def handlePressingButton(self):
        if self.buttonPressed != self.lastPressed:
            if self.buttonPressed:
                pyautogui.mouseDown()
            else:
                pyautogui.mouseUp()

    def moveCursor(self, dx, dy):
        cursor = ctypes.wintypes.POINT()
        ctypes.windll.user32.GetCursorPos(ctypes.byref(cursor))
        x = cursor.x + int(dx)
        y = cursor.y + int(dy)
        ctypes.windll.user32.SetCursorPos(x, y)

    def connect(self):
        while not self.connection_established:
            try:
                self.ser = serial.Serial(port=self.com_port, baudrate=115200, timeout=1)
                self.connection_established = True
                print(f"Connection with {self.com_port} established!")
            except serial.SerialException as e:
                print(f"Can't connect with {self.com_port}. Error: {e}")

    def read_data(self):
        while True:
            byteValues = [0, 0, 0]
            for i in range(3):
                bytes = self.ser.read(2)
                byteValues[i] = int.from_bytes(bytes, byteorder="little", signed=False)
            self.scaleAndWriteValuesToFloats(byteValues)
            self.buttonPressed = self.checkIfButtonPressed(byteValues)
            self.handlePressingButton()
            self.moveCursor(self.values[0] * self.sensitivity, self.values[1] * self.sensitivity)
            self.lastPressed = self.buttonPressed

    def start_reading_thread(self):
        thread = threading.Thread(target=self.read_data, daemon=True)
        thread.start()
