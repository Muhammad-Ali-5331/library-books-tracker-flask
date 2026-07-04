from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-books-collection.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy()
db.init_app(app)

with app.app_context():
    class Book(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        title = db.Column(db.String(250), unique=True, nullable=False)
        author = db.Column(db.String(250), nullable=False)
        rating = db.Column(db.Float, nullable=False)

    db.create_all()

    # Check before insert
    if not db.session.query(Book).filter_by(title="What a Potter").first():
        new_book = Book(title="What a Potter", author="Varuana Ajmani", rating=9.7)
        db.session.add(new_book)
        db.session.commit()

    data = db.session.query(Book).all()
    for book in data:
        print(book.title)