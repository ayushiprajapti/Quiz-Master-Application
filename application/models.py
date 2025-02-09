from .database import db
from flask_security import UserMixin, RoleMixin

class User(db.Model, UserMixin):
    #required for flask security, authorization and authentication
    id = db.Column(db.Integer, primary_key = True)
    email=db.Column(db.String, unique = True, nullable = False)
    password = db.Column(db.String, nullable = False)
    full_name = db.Column(db.String, nullable = False)
    Qualification = db.Column(db.String, nullable = False)
    DOB = db.Column(db.String, nullable = False)
    fs_uniquifier = db.Column(db.String, unique = True, nullable = False) #Token generation for identification of the user. Bcz we are creating API's
    active = db.Column(db.Boolean, nullable = False) #For more admin functions, similar to block unblock or flagging 
    roles = db.relationship('Role', backref = "bearer", secondary = 'users_roles')
    # extra attributes 

class Role(db.model, RoleMixin):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.String)

class UserRoles(db.Model): #flask sqlalchemy will convert this name into the table name as user_roles
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))

#class Subject():

#class Chapter():

#class Quiz():

#class Questions():

#class Score():