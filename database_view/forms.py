from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField,SubmitField

class AddForm(FlaskForm):
    name = StringField('Name of Puppy')
    submit = SubmitField('Add Puupy')

class DelForm(FlaskForm):
    id = IntegerField("id number of puppy to remove")
    submit = SubmitField("Remove Puppy")
class OwnerForm(FlaskForm):
    name = StringField('add name of the owner')
    puppy_id= IntegerField('new_id')
    submit = SubmitField('Add Owner')
    