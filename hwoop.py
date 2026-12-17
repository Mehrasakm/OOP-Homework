class Timer:
    def __init__(self, seconds=0):
        self.seconds = max(0, seconds)

    def tick(self, step=1):
        self.seconds = max(0, self.seconds - step)

    def is_done(self):
        return self.seconds == 0


timer1 = Timer(5)
timer2 = Timer(10)

timer1.tick()
timer1.tick(2)

timer2.tick(3)

print(timer1.seconds)
print(timer1.is_done())

print(timer2.seconds)
print(timer2.is_done())


class Course:
    def __init__(self, title):
        self.title = title
        self.students = []

    def enroll(self, name):
        if name and name not in self.students:
            self.students.append(name)
            return True
        return False

    def count(self):
        return len(self.students)


course1 = Course("Python")
course2 = Course("Math")

print(course1.enroll("Ali"))
print(course1.enroll("Sara"))
print(course1.enroll("Ali"))

print(course2.enroll("John"))

print(course1.count())
print(course2.count())

print(course1.students)
print(course2.students)


class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = max(0, price)

    @property
    def price(self):
        return self.__price

    def discount(self, percent):
        if 0 <= percent <= 100:
            self.__price = self.__price * (1 - percent / 100)
            return True
        return False


p1 = Product("Laptop", 1000)
p2 = Product("Phone", -200)

print(p1.price)
print(p2.price)

print(p1.discount(20))
print(p1.price)

print(p1.discount(120))
print(p1.price)


class Email:
    def send(self, message):
        return "Email: " + message


class SMS:
    def send(self, message):
        return "SMS: " + message


def notify_all(channels, message):
    results = []

    for channel in channels:
        results.append(channel.send(message))

    return results


channels = [Email(), SMS()]

results = notify_all(channels, "Hello!")

print(results)


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title == title:
                return book

        return None

    def long_titles(self):
        titles = []

        for book in self.books:
            if book.is_long():
                titles.append(book.title)

        return titles


library = Library()

book1 = Book("Python", "Ann", 200)
book2 = Book("Java", "John", 450)
book3 = Book("C++", "Mike", 500)

library.add(book1)
library.add(book2)
library.add(book3)

print(library.find("Java").info())
print(library.find("C#"))

print(library.long_titles())



from abc import ABC, abstractmethod


class Exporter(ABC):

    @abstractmethod
    def export(self, rows):
        pass


class TextExporter(Exporter):

    def export(self, rows):
        return "\n".join(rows)


class CsvExporter(Exporter):

    def export(self, rows):
        return ",".join(rows)


text_exporter = TextExporter()
csv_exporter = CsvExporter()

rows = ["Ali", "Sara", "John"]

print(text_exporter.export(rows))
print(csv_exporter.export(rows))

print(text_exporter.export([]))
print(csv_exporter.export([]))

exporters = [text_exporter, csv_exporter]

for exporter in exporters:
    print(exporter.export(rows))
    
    
    
    
