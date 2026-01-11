
from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def query(self, sql: str):
        pass

class RealDatabase(Database):
    def query(self, sql: str):
        print("Executing query: " + sql)

class DatabaseProxy(Database):
    def __init__(self, hasAccess: bool):
        self.realDatabase = RealDatabase()
        self.hasAccess = hasAccess
    
    def query(self, sql: str):
        if self.hasAccess:
            self.realDatabase.query(sql)
        else:
            print("Access denied. Query cannot be executed.")

if __name__ == "__main__":
    userDb = DatabaseProxy(False)
    adminDb = DatabaseProxy(True)

    userDb.query("SELECT FROM users")
    adminDb.query("SELECT FROM users")
