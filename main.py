from flask import Flask, render_template,request
from flask_wtf import FlaskForm
from werkzeug.utils import redirect
from wtforms.fields.numeric import IntegerField
from wtforms.fields.simple import StringField, SubmitField
from wtforms.validators import InputRequired, NumberRange
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "fallback-for-dev-only")

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-books-collection.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy()
db.init_app(app)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), unique=True, nullable=False)
    author = db.Column(db.String(250), nullable=False)
    rating = db.Column(db.Float, nullable=False)


with app.app_context():
    db.create_all()


class addBook(FlaskForm):
    book_name = StringField(label="Book Name ",validators=[InputRequired()])
    author_name = StringField(label="Author Name ", validators=[InputRequired()])
    rating = IntegerField(label="Rating ", validators=[InputRequired(),NumberRange(0,10)])
    submit = SubmitField(label="Submit")


class editRating(FlaskForm):
    new_rating  = IntegerField(label="New Rating ", validators=[InputRequired(),NumberRange(0,10)])
    submit = SubmitField(label="Submit")


@app.route('/')
def home():
    return render_template("index.html",data=db.session.query(Book).all())


@app.route("/add",methods=["GET","POST"])
def add():
    form = addBook()
    if form.validate_on_submit():
        new_book = Book(title= form.book_name.data,author=form.author_name.data,rating=form.rating.data)
        db.session.add(new_book)
        db.session.commit()
        return redirect('/')
    return render_template("add.html",form=form)


@app.route('/edit/<int:id>',methods=["GET","POST"])
def edit(id):
    rating_edit_form = editRating()
    if rating_edit_form.validate_on_submit():
        book_to_update = db.session.query(Book).filter_by(id=id).first()
        book_to_update.rating = rating_edit_form.new_rating.data
        db.session.commit()
        return redirect('/')
    return render_template("editrating.html",form = rating_edit_form,book=db.session.query(Book).filter_by(id=id).first())


@app.route('/delete/<int:id>')
def delete(id):
    book_to_delete = db.session.query(Book).filter_by(id=id).first()
    db.session.delete(book_to_delete)
    db.session.commit()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)
