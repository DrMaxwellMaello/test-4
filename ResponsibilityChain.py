
from abc import ABC, abstractmethod
from enum import Enum


class Handler(ABC):
    @abstractmethod
    def handleRequest(self, request: Request):
        pass

    @abstractmethod
    def setNextHandler(self, nextHandler: Handler):
        pass

class ConcreteHandlerPost(Handler):
    def __init__(self):
        self.nextHandler = None

    def handleRequest(self, request: Request):
        if request.getType() == RequestType.POST:
            print("ConcreteHandlerPost handled the request.")
        elif self.nextHandler != None:
            self.nextHandler.handleRequest(request)

    def setNextHandler(self, nextHandler: Handler):
        self.nextHandler = nextHandler

class ConcreteHandlerGet(Handler):
    def __init__(self):
        self.nextHandler = None
    
    def handleRequest(self, request: Request):
        if request.getType() == RequestType.GET:
            print("ConcreteHandlerGet handled the request.")
        elif self.nextHandler != None:
            self.nextHandler.handleRequest(request)
    
    def setNextHandler(self, nextHandler: Handler):
        self.nextHandler = nextHandler

class Request:
    def __init__(self, type: RequestType):
        self.type = type
    
    def getType(self) -> RequestType:
        return self.type

class RequestType(Enum):
    POST = 1
    GET = 2

if __name__ == "__main__":
    handlerPost = ConcreteHandlerPost()
    handlerGet = ConcreteHandlerGet()

    handlerPost.setNextHandler(handlerGet)

    requestPost = Request(RequestType.POST)
    requestGet = Request(RequestType.GET)

    handlerPost.handleRequest(requestPost)
    handlerGet.handleRequest(requestGet)