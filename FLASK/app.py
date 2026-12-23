from flask import Flask, render_template, request
from models import db, Details
from flask_migrate import Migrate

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:root@localhost/hello'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)
migrate=Migrate(app, db)

@app.route('/')
def home():
    return "Flask MYSQL APP CONNECTED!"

@app.route('/details/add', methods=['GET', 'POST'])
def add_details():
    if request.method=='POST':
        name=request.form['name']
        age=request.form['age']
        email=request.form['email']

        new_details=Details(name=name, age=age, email=email)
        db.session.add(new_details)
        db.session.commit()

    return render_template('details_add.html')

if __name__ == '__main__':
    app.run(debug=True)
