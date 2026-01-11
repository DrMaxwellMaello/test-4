
from abc import ABC, abstractmethod


class Device(ABC):
    @abstractmethod
    def print(self, data: str):
        pass

class Monitor(Device):
    def print(self, data: str):
        print("Displaying on monitor: " + data)
    
class Printer(Device):
    def print(self, data: str):
        print("Printing to paper: " + data)

class Output(ABC):
    def __init__(self, device: Device):
        self.device = device

    @abstractmethod
    def render(self, data: str):
        pass

class TextOutput(Output):
    def __init__(self, device: Device):
        super().__init__(device)

    def render(self, data: str):
        print("Text: " + data)

class ImageOutput(Output):
    def __init__(self, device: Device):
        super().__init__(device)

    def render(self, data: str):
        print("Image: [Binary data: " + data + "]")

if __name__ == "__main__":
    monitor = Monitor()
    printer = Printer()

    textOnMonitor = TextOutput(monitor)
    textOnPrinter = TextOutput(printer)

    textOnMonitor.render("Hello, world!")
    textOnPrinter.render("Hello, world!")

    imageOnMonitor = ImageOutput(monitor)
    imageOnMonitor.render("101010101")