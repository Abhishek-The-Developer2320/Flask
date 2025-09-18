from flask import Flask,render_template,session,flash,redirect,url_for,session
from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,StringField
app=Flask(__name__)
app.config['SECRET_KEY']='mykey'
class SimpleForm(FlaskForm):
    breed = StringField('what you want to add')
    submit = SubmitField('Click ME.')
@app.route('/',methods=['GET','Post'])
def index():
    breed=""
    form = SimpleForm()
    if form.validate_on_submit():
        session['breed'] = form.breed.data
        # form.breed.data=''
        flash(f"changed to :{session['breed']}")
        return redirect(url_for('index'))
    return render_template('index.html',form=form,breed=breed)

if __name__=="__main__":
    app.run()
    
