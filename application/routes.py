from .database import db
from .models import User, Role, Quiz,User_quiz
from .resources import roles_list
from flask import current_app as app, jsonify, request
from flask_security import auth_required, roles_required, current_user, roles_accepted,login_user
from werkzeug.security import check_password_hash, generate_password_hash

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

@app.route('/api/home')
@auth_required('token')
@roles_accepted('User','Admin') #and
#@roles_accepted(['User','Admin']) #or
def user_home():
    user = current_user
    return jsonify({
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "qualification":user.qualification,
        "dob" : user.dob,
        "quiz": [  
            {
                "id": quiz.id,
                "name": quiz.name,
                "description": quiz.description,
            } for quiz in user.quiz
        ],
        "score": [  
            {
                "id": score.id,
                "quiz_id": score.quiz_id,
                "marks": score.marks
            } for score in user.score
        ]
    })


@app.route('/api/login', methods=['POST'])
def user_login():
    body = request.get_json()
    email = body['email']
    password = body['password']
    if not email:
        return jsonify({
            'message': 'Email Required'
        }),400
    user = app.security.datastore.find_user(email=email)
    if user:
        if check_password_hash(user.password,password):
            login_user(user) #out of session otherwise, all other would fail
            return jsonify({
                "id": user.id,
                "username": user.username,
                "auth-token":user.get_auth_token()                                        
            })
        else:
            return jsonify({
                'message':"Invalid Password"
            }),400
    else:
        return jsonify({
            "message":"User Not Found"
        })    


@app.post('/api/register')
def create_user():
    credentials = request.get_json()
    if not app.security.datastore.find_user(email = credentials['email'], username = credentials['username']):
        app.security.datastore.create_user(email = credentials['email'] ,
                                           username = credentials['username'],
                                           password = generate_password_hash(credentials['password']),
                                           roles = ['User'],
                                           full_name = credentials['full_name'],
                                           qualification = credentials['qualification'],
                                           dob = credentials['dob'] )   
        db.session.commit()
        return jsonify({
            "message": "User Created Successfully"
        }), 201
    
    return jsonify({
        "message": "User Already Exists"
    }), 400


# Route to change attempted_status of quiz from Pending to Visited
@app.route('/api/review/<int:quiz_id>',methods=['PATCH'])
@auth_required('token')
@roles_accepted('User')
def review(quiz_id):
    user_id = current_user.id
    user_quiz_entry = User_quiz.query.filter_by(quiz_id=quiz_id, user_id=user_id).first()
    if not user_quiz_entry:
        return {"message": "User has not been assigned this quiz"}, 404
    user_quiz_entry.attempted_status = "Visited"
    db.session.commit()
    db.session.commit()
    return jsonify({
        "message": 'Quiz Viewed '
    })


# Route to change attempted_status of quiz from Visited to Attempted
@app.route('/api/attempted/<int:quiz_id>',methods=['PATCH'])
@auth_required('token')
@roles_accepted('User')
def attempted(quiz_id):
    user_id = current_user.id 
    user_quiz_entry = User_quiz.query.filter_by(quiz_id=quiz_id, user_id=user_id).first()
    if not user_quiz_entry:
        return jsonify({"message": "User has not been assigned this quiz"}), 404
    if user_quiz_entry.attempted_status == "Visited":
        user_quiz_entry.attempted_status = "Attempted"
        db.session.commit()
        return jsonify({"message": "Quiz Attempted"})
    return jsonify({"message": "Quiz must be Visited before being Attempted"}), 400


#Route change New_status from Newly Added to Seen
#@app.route('/api/newquiz/<int:quiz_id>')
#@auth_required('token')
#@roles_accepted('User')
#def newquiz(quiz_id):
#   quiz=Quiz.query.get(quiz_id)
#   quiz.new_status = 'Seen'
#   db.session.commit()
#   return jsonify({
#        'message': 'Newly Added Quiz Seen'
#   })

#Route change New_status from Seen to Old
#@app.route('/api/newquiz/<int:quiz_id>')
#@auth_required('token')
#roles_accepted('User')
#def oldquiz(quiz_id):
#   quiz=Quiz.query.get(quiz_id)
#    if quiz.new_status == "Seen":
#       quiz.new_status='Old'
#       db.session.commit()
#       return jsonify({
#           "message": 'Attempted Quiz'
#       })