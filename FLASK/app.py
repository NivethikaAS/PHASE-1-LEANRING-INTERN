from flask import Flask, render_template, request
app=Flask(__name__)

@app.route('/')
def hello_world():
    number=10
    return render_template('home.html',number=number,name="Nivaethika")

@app.route('/about')
def about_function():
    print(request.args)       
    name=request.args.get('name')
    age=request.args.get('age')
    courses=["python","java","c++"]
    return render_template('about.html', name=name, age=age,courses=courses)

@app.route('/contact/<int:number>')
def contact_function(number):
    return render_template('contact.html', number=number)

@app.route('/home')
def home_function():
    return render_template('home.html')

@app.template_filter('half')
def half_fil(n):
    return n/2

if __name__ == '__main__':
    app.run(debug=True)