import os
from forms import AddForm,DelForm,OwnerForm
from flask import Flask , render_template,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

app.config['SECRET_KEY']='mykey'

#SQL Database Connection

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+os.path.join(basedir,'data.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db =SQLAlchemy(app)
Migrate(app,db)

#Models

class Puppy(db.Model):
    __tablename__='puppies'
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(30))

    owner = db.relationship('Owner',backref = 'Puppy',uselist=False)

    def __init__(self,name,id):
        self.name=name
        self.id = id
    
    def __repr__(self):
        if self.owner:
            return f" Id no.{self.id} : Puppy name is {self.name} and owner is {self.owner.name}"
        else:
            return f" Id no.{self.id} : puppy name is {self.name} and has no owner yet"
class Owner(db.Model):
    __tablename__='owners'
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(40))
    puppy_id = db.Column(db.Integer,db.ForeignKey('puppies.id'))

    def __init__(self,name,puppy_id):
        self.name=name
        self.puppy_id = puppy_id
@app.route('/')
def index():
    return render_template('home.html')
@app.route('/add',methods=['GET','POST'])
def add_pup():
    form = AddForm()
    if form.validate_on_submit():
        name=form.name.data
        new_pup =Puppy(name)
        db.session.add(new_pup)
        db.session.commit()
        return redirect(url_for('list_pup'))
    return render_template('add.html',form=form)

@app.route('/list')
def list_pup():
    puppies = Puppy.query.all()
    return render_template('list.html',puppies=puppies)

@app.route('/delete',methods =['GET','POST'])
def del_pup():
    form = DelForm()
    if form.validate_on_submit():
        id = form.id.data
        pup = Puppy.query.get(id)
        db.session.delete(pup)
        db.session.commit()

        return redirect(url_for('list_pup'))
    
    return render_template('delete.html',form=form)
@app.route('/add_owner',methods=['GET','POST'])
def add_Owner():
    form = OwnerForm()
    if form.validate_on_submit():
        name = form.name.data
        puppy_id = form.puppy_id.data
        new_owner = Owner(name,puppy_id)
        db.session.add(new_owner)
        db.session.commit()
        return redirect(url_for('list_pup'))
    return render_template('add_owner.html',form=form)
if __name__=="__main__":
    app.run(debug=True)




