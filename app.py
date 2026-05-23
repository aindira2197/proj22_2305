from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///companies.db'

db = SQLAlchemy(app)


class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))


@app.route('/')
def home():

    companies = Company.query.all()

    text = ""

    for company in companies:
        text += f"{company.name}<br>"

    return text


@app.route('/add/<name>')
def add(name):

    company = Company(name=name)

    db.session.add(company)
    db.session.commit()

    return "Company Added"


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
