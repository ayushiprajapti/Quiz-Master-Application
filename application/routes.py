from flask import current_app as app, jsonify
from flask_security import auth_required, roles_required, current_user

@app.route('/', methods = ['GET'])
def home():
    return "<h1>This is my home page</h1>"

@app.route('/api/admin')
@auth_required('token') #authentication
@roles_required('Admin') #RBAC/Authorization
def admin_home():
    return {
        "message": "admin logged in successfully"
    }

@app.route('/api/user')
@auth_required('token')
@roles_required(['user','admin']) #and
#@roles_accepted(['user','admin']) #or
def user_home():
    user = current_user
    return jsonify({
        "username": user.username,
        "email": user.email,
        "password": user.password,
        "full_name": user.full_name,
        "Qualification":user.Qualification,
        "DOB" : user.DOB
    })