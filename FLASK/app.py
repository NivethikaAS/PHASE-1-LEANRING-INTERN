from flask import Flask, render_template, request
from models import db
from flask_migrate import Migrate

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:root@localhost/hello'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)
migrate=Migrate(app, db)

@app.route('/')
def home():
    return "Flask MYSQL APP CONNECTED!"

if __name__ == '__main__':
    app.run(debug=True)
