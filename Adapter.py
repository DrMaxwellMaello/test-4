
from abc import ABC, abstractmethod


class ExternalLogger:
    def logMessage(self, msg: str):
        print("External log: " + msg)

class Logger(ABC):
    @abstractmethod
    def log(self, message: str):
        pass

class LoggerAdapter(Logger):
    def __init__(self, externalLogger: ExternalLogger):
        self.externalLogger = externalLogger
    
    def log(self, message: str):
        self.externalLogger.logMessage(message)

if __name__ == "__main__":
    externalLogger = ExternalLogger()
    logger = LoggerAdapter(externalLogger)

    logger.log("This is a test message.")

