from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///site.db' 

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"Todo('{self.id}', '{self.content}')"

with app.app_context():      
    db.create_all()

@app.route("/")
def hello_world():
    todo = Todo(content="My first todo!")
    db.session.add(todo)
    db.session.commit()
    Tp = Todo.query.all()
    print(Tp)
    return render_template("index.html",todos=Tp)

@app.route("/rhythm")
def hello_rhtyhm():
    return "<p>Hello, Rhythm!</p>"

if __name__ == "__main__":
    app.run(debug=True, port=5125)
