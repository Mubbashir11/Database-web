from flask import Flask, request
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime



app= Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] ='sqlite:///mobi.db'

db= SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable= False)
    desc = db.Column(db.String(500), nullable= False)
    date_created = db.Column(db.DateTime, default = datetime.utcnow)

    def __repr__(self) -> str:
        return f'{self.sno} - {self.title}'

@app.route("/", methods=['GET', 'POST'])
def welcome(): 
    if request.method == "POST":
        print(request.form['title'])
    todo = Todo(title = "My first todo ", desc = "Add your first todo")
    db.session.add(todo)
    db.session.commit()
    alltodo= Todo.query.all()
    return render_template ("index.html", alltodo=alltodo)

@app.route("/show")
def show():
    alltodo= Todo.query.all()
    return 


if __name__ == '__main__':
    app.run(debug=True)
