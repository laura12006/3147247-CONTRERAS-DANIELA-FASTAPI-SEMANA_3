# exceptions.py

class BookNotFoundError(Exception):
    def __init__(self, isbn: str):
        self.isbn = isbn
        self.message = f"El libro con ISBN {isbn} no se encontró."
        super().__init__(self.message)

class BookNotAvailableError(Exception):
    def __init__(self, isbn: str):
        self.isbn = isbn
        self.message = f"El libro con ISBN {isbn} no está disponible."
        super().__init__(self.message)

class DuplicateISBNError(Exception):
    def __init__(self, isbn: str):
        self.isbn = isbn
        self.message = f"El libro con ISBN {isbn} ya está registrado."
        super().__init__(self.message)

class InvalidBookDataError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class LibraryFullError(Exception):
    def __init__(self):
        self.message = "La biblioteca ha alcanzado el límite de libros prestados."
        super().__init__(self.message)
