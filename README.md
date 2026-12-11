# Object Oriented Programming Lab – Bookstore

## Description

This project is a Python Object-Oriented Programming (OOP) exercise that models two objects used in a bookstore: a Book and a Coffee.

The project demonstrates the use of Python classes, constructors, attributes, methods, properties, and validation.

## Classes and Functionality

### 1. Book Class

The Book class represents a book.

**Attributes:**
- `title`: The title of the book.
- `page_count`: The number of pages in the book.

**Methods:**
- `turn_page()`: Prints a message when a book page is turned.

**Validation:**
- The page count must be an integer.
- If the page count is invalid, it prints `page_count must be an integer`.

### 2. Coffee Class

The Coffee class represents a coffee object.

**Attributes:**
- `size`: The size of the coffee.
- `price`: The price of the coffee.

**Methods:**
- `tip()`: Prints a message and increases the coffee price by 1.

**Validation:**
- The coffee size must be Small, Medium, or Large.
- If the size is invalid, it prints `size must be Small, Medium, or Large`.

## Technologies Used

- Python
- Pipenv
- Pytest
- Git and GitHub

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/castrox808/python-oop1-lab.git
   ```

2. Navigate into the project:

   ```bash
   cd python-oop1-lab
   ```

3. Install dependencies:

   ```bash
   pipenv install
   ```

4. Activate the virtual environment:

   ```bash
   pipenv shell
   ```

## Running Tests

Run all tests:

```bash
pytest
```

Run Book tests:

```bash
pytest -x lib/testing/book_test.py
```

Run Coffee tests:

```bash
pytest -x lib/testing/coffee_test.py
```

## Project Structure

```text
python-oop1-lab/
│
├── lib/
│   ├── book.py
│   ├── coffee.py
│   └── testing/
│       ├── book_test.py
│       ├── coffee_test.py
│       └── conftest.py
│
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore
```

## Author

castrox808

## License

See [LICENSE.md](LICENSE.md).
## Application Screenshot

book-coffee-screenshot.png