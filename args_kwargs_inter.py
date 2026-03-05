
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def get_area(self, cm_or_mm):
        pass

class Rectangle(Shape):
    def __int__(self, widht, height):
        self.width = widht
        self.height = height
    def get_area(self, cm_or_mm):
        return self.width * self.height

# interface - contract - feature
class PrintRoundShapes(ABC):
    @abstractmethod
    def print_round_corners(self):
        pass

class Circle(Shape, PrintRoundShapes):
    def __int__(self, radius):
        self.radius = radius
    def get_area(self, cm_or_mm):
        return self.radius **2 * 3.14
    def print_round_corners(self):
        print('round corners...')

class DataProcessor(ABC):
    @abstractmethod
    def process(self, *args, **kwargs):
        """Abstract method that subclasses must implement."""
        pass

class FileProcessor(DataProcessor):
    def process(self, *args, **kwargs):
        filename = kwargs.get('filename', 'default.txt')
        print(f"Processing file: {filename}")

class ServerProcessor(DataProcessor):
    # This implementation takes a URL and a timeout
    def process(self, *args, **kwargs):
        url = args[0] if args else "localhost"
        timeout = kwargs.get('timeout', 10)
        print(f"Connecting to {url} with a {timeout}s timeout")

# Usage
file_proc = FileProcessor()
file_proc.process(filename="report.csv")

api_proc = ServerProcessor()
api_proc.process("https://api.example.com", timeout=30)

class A(ABC):
    @abstractmethod
    def foo(self, **kwargs):
        pass

class B(A):
    def foo(self, **kwargs):
        print(kwargs)

b = B()
b.foo(x=23)
