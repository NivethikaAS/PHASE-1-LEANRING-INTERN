from flask import Flask, render_template, request, redirect, url_for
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
        return redirect(url_for('list_details'))

    return render_template('details_add.html')

@app.route('/details/list')
def list_details():
    details=Details.query.all()
    return render_template('details_list.html', details=details)

@app.route('/details/edit/<int:id>', methods=['GET','POST'])
def edit_details(id):
    data=Details.query.get(id)
    if request.method=='POST':
        data.name=request.form['name']
        data.age=request.form['age']
        data.email=request.form['email']
        db.session.commit()
        return redirect(url_for('list_details'))
    return render_template('details_edit.html',details=data)

@app.route('/details/delete/<int:id>', methods=['GET','DELETE'])
def delete_details(id):
    data=Details.query.get(id)
    
    db.session.delete(data)
    db.session.commit()
    return redirect(url_for('list_details'))

if __name__ == '__main__':
    app.run(debug=True)
