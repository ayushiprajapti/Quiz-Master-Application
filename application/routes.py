from .database import db
from .models import User, Role, Quiz,User_quiz,User_answers,Question,Score
from .resources import roles_list
from flask import current_app as app, jsonify, request,render_template
from flask_security import auth_required, roles_required, current_user, roles_accepted,login_user
from werkzeug.security import check_password_hash, generate_password_hash
from .utils import roles_list

#Main Page
@app.route('/', methods = ['GET'])
def home():
    return render_template('index.html')


#Admin Home Page
@app.route('/api/admin')
@auth_required('token') #authentication
@roles_required('Admin') #RBAC/Authorization
def admin_home():
    return {
        "message": "Admin logged in successfully"
    }

#User Home Page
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
        "roles": roles_list(user.roles)
    })

#Admin User Login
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
                "auth-token":user.get_auth_token(),
                "roles": roles_list(user.roles)                                        
            })
        else:
            return jsonify({
                'message':"Invalid Password"
            }),400
    else:
        return jsonify({
            "message":"User Not Found"
        })    

#User Registration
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


# Route to change attempted_status of quiz from Visited to Attempted and add remarks
@app.route('/api/attempted/<int:quiz_id>', methods=['PATCH'])
@auth_required('token')
@roles_accepted('User')
def attempted(quiz_id):
    body = request.get_json()
    user_id = current_user.id 
    # Get the user's specific quiz entry
    user_quiz_entry = User_quiz.query.filter_by(quiz_id=quiz_id, user_id=user_id).first()

    if not user_quiz_entry:
        return jsonify({"message": "User has not been assigned this quiz"}), 404

    # Update remarks
    if "remarks" in body:  # Ensure 'remarks' exists in request body
        user_quiz_entry.remarks = body["remarks"]
    # Update status if it's "Visited"
    if user_quiz_entry.attempted_status == "Visited":
        user_quiz_entry.attempted_status = "Attempted"
        db.session.commit()
        return jsonify({"message": "Quiz Attempted", "remarks": user_quiz_entry.remarks})
    return jsonify({"message": "Quiz must be Visited before being Attempted"}), 400


#Route to Submit
@app.route('/api/submit_quiz/<int:quiz_id>', methods=['POST'])
@auth_required('token')
@roles_accepted('User')
def submit_quiz(quiz_id):
    body = request.get_json()
    user_id = current_user.id  
    answers = body.get("answers", [])
    total_score=0
    for answer in answers:
        question_id = answer["question_id"]
        selected_answer = answer["selected_answer"]
        question = Question.query.get(question_id)
        is_correct = question.correct_answer == selected_answer if question else False
        # Save user answer
        user_answer = User_answers(
            user_id=user_id,
            question_id=question_id,
            selected_answer=selected_answer,
            is_correct=is_correct
        )
        db.session.add(user_answer)
        
        if is_correct:
            total_score+=1
    user_quiz_entry = User_quiz.query.filter_by(quiz_id=quiz_id, user_id=user_id).first()
    if user_quiz_entry:
        user_quiz_entry.score = str(total_score)  # Store as string since column is String
        user_quiz_entry.attempted_status = "Attempted"
        db.session.commit()

    db.session.commit()
    return jsonify({"message": "Quiz submitted successfully!"})


#Route to View Score
@app.route('/api/view_score/<int:quiz_id>', methods=['GET'])
@auth_required('token')
@roles_accepted('User')
def view_score(quiz_id):
    user_id = current_user.id  
    total_correct = User_answers.query.filter_by(user_id=user_id, is_correct=True).count()
    score_entry = Score.query.filter_by(user_id=user_id, quiz_id=quiz_id).first()
    if score_entry:
        score_entry.total_scored = total_correct
    else:
        score_entry = Score(user_id=user_id, quiz_id=quiz_id, total_scored=total_correct)
        db.session.add(score_entry)
    db.session.commit()
    return jsonify({"total_score": total_correct})


#Route to View the Quiz detials
@app.route("/api/quiz/details/<int:quiz_id>", methods=["GET"])
@auth_required('token')
@roles_accepted('User', 'Admin')
def get_quiz_details(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return {"message": "Quiz not found"}, 404

    quiz_details = {
        "name": quiz.name,
        "time_duration": quiz.time_duration,
        "description": quiz.description
    }

    return quiz_details
