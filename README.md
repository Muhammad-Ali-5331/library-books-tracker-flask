# Library Books Tracker

A Flask web app for managing a personal book collection. Add books with title, author, and rating — then edit ratings or delete entries from a clean homepage list. Data is stored in SQLite via Flask-SQLAlchemy.

---

## Features

- Add books with title, author, and rating (0–10)
- Edit a book's rating at any time
- Delete books from the collection
- Form validation via Flask-WTF (required fields, rating range enforcement)
- SQLite database auto-created on first run

---

## Pages

| Route | Purpose |
|---|---|
| `GET /` | Homepage — lists all books with Edit and Delete buttons |
| `GET /add` | Add book form |
| `POST /add` | Validates and saves new book, redirects to home |
| `GET /edit/<id>` | Edit rating form — pre-filled with book title |
| `POST /edit/<id>` | Saves updated rating, redirects to home |
| `GET /delete/<id>` | Deletes book, redirects to home |

---

## Data Model

```python
class Book(db.Model):
    id      # Integer, primary key
    title   # String(250), unique
    author  # String(250)
    rating  # Float (validated 0–10 on input)
```

---

## Project Structure

```
library-books-tracker-flask/
├── main.py          # Flask app — routes, forms, DB model
├── requirements.txt
└── templates/
    ├── base.html        # Base layout
    ├── index.html       # Book list with edit/delete links
    ├── add.html         # Add book form
    └── editrating.html  # Edit rating form
```

---

## Setup

### 1. Clone & install

```bash
git clone https://github.com/Muhammad-Ali-5331/library-books-tracker-flask.git
cd library-books-tracker-flask
pip install flask flask-sqlalchemy flask-wtf wtforms
```
### 2. Run

```bash
python main.py
```

App runs at `http://localhost:5000`. The SQLite database (`new-books-collection.db`) is created automatically on first run.

---
