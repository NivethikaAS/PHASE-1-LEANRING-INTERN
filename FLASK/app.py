from flask import Flask, render_template, request
app=Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('home.html')

@app.route('/about')
def about_function():
    print(request.args)       
    name=request.args.get('name')
    age=request.args.get('age')
    return render_template('about.html', name=name, age=age)

@app.route('/contact/<int:number>')
def contact_function(number):
    return render_template('contact.html', number=number)

if __name__ == '__main__':
    app.run(debug=True)