from user import User

users = [User(1,'Jose','mypassword'),
    User(2,'Mimi','secret')]

username_table = {u.username:u for u in users} 
userid_table = {u.id:u for u in users} 


def authenticate(username,passw):
    user = username_table.get(username,None)
    if user and passw==user.password:
        return user
    


def identity(payload):
    user_id = int(payload['identity'])
    return userid_table.get(user_id,None)

