from flask import Flask, render_template,request
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('home.html')
@app.route('/thank')
def thankk():
    f,g,h=0,0,0
    user = request.args.get('username')
    for char in user:
        if char.islower():
            f=1
        if char.isupper():
            g=1
        if char.isdigit():
            h=1
    return render_template('thankyou.html',f=f,g=g,h=h)
if __name__=="__main__":
    app.run(debug=True)
