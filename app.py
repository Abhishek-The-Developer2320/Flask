from flask import Flask
app=Flask(__name__)
@app.route('/')
def welcome():
    return "Hello"
@app.route('/page')
def routing():
    return "page"
@app.route('/index/<name>')
def second(name):
    if name[len(name)-1]=="Y" or name[len(name)-1]=="y" :
        name.remove(len(name)-1)
        name+="ing"
    else:
        name+="y"
    return f"This is {name}"
if __name__=="__main__":
    app.run(debug=True)