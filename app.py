from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def home_page():
    print("flask framework project")
    return render_template('home.html',language="C++",framework="flask",numbers=[1,2,3,4,5])


@app.route('/admin')
def about_page():
    # print(request.args)
    # print(request.args['name'])
    # print(request.args.get('age'))
    return render_template('admin.html')


@app.route('/contact/<int:age>')
def contact_page(age):
    print(age)
    return render_template('contact.html',data = "fraMeWOrK",number=5)

@app.template_filter('double')
def double_num(n):
    return n*2

@app.template_filter('sqrt')
def sqrtval(n):
    return n*n

if __name__ == '__main__':

    app.run(port=5001,debug=True)