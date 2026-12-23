from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()

class Details(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    age=db.Column(db.Integer, nullable=False)
    email=db.Column(db.String(100), unique=True)
    username=db.Column(db.String(100), unique=True,)
    description=db.Column(db.Text)
    avg=db.Column(db.Float,default=0.0)
