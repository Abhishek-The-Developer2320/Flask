import os
from flask import Flask, request, jsonify
from flask_restful import Resource, Api
from flask_jwt_extended import JWTManager, jwt_required, create_access_token, get_jwt_identity
from secure_check import authenticate, identity   # your functions
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey'  
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+os.path.join(basedir,'data.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
db=SQLAlchemy(app)
Migrate(app,db)

api = Api(app)
jwt = JWTManager(app)

#####################################
class Puppy(db.Model):
    name=db.Column(db.String(80),primary_key=True)

    def __init__(self,name):
        self.name=name
    def json(self):
        return {'name':self.name}
    












puppies = []


# ----------------------
# Login route (uses authenticate)
# ----------------------
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username", None)
    password = data.get("password", None)

    user = authenticate(username, password)   # ✅ using your function
    if not user:
        return jsonify({"msg": "Bad credentials"}), 401

    # Save user.id as token identity
    access_token = create_access_token(identity=str(user.id))
    return jsonify(access_token=access_token)


# ----------------------
# Puppy endpoints
# ----------------------
class PuppyNames(Resource):
    def get(self, name):
        pup=Puppy.query.filter_by(name=name).first()
        if pup:
            return pup.json()
        else:
            return {'name': None}, 404
    
    def post(self, name):
        pup = Puppy(name=name)
        db.session.add(pup)
        db.session.commit()

    def delete(self, name):
        pup =Puppy.query.filter_by(name=name).first()
        db.session.delete(pup)
        db.session.commit()
        return {'note': 'deleted success'}


class AllNames(Resource):
    @jwt_required()
    def get(self):
        # ✅ get_jwt_identity() gives us the id stored in token
        puppies = Puppy.query.all()
        current_user_id = get_jwt_identity()

        # Use your identity function
        user = identity({'identity': current_user_id})

        return {
            'current_user': user.username if user else None,
            'puppies': [pup.json() for pup in puppies]
        }
class UpdateName(Resource):
    def put(self,name1,name2):
        pup =Puppy.query.filter_by(name=name1).first()
        db.session.delete(pup)
        pup = Puppy(name=name2)
        db.session.add(pup)
        db.session.commit()
        return {'note''Updated'}

api.add_resource(PuppyNames, '/puppy/<string:name>')
api.add_resource(AllNames, '/puppies')
api.add_resource(UpdateName, '/puppy/<string:name1>/<string:name2>')


if __name__ == '__main__':
    app.run(debug=True)
