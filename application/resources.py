from flask_restful import Api, Resource, reqparse
from .models import *
from flask_security import auth_required, roles_required, roles_accepted, current_user

api = Api()

#request body for admin
parser=reqparse.RequestParser()
parser.add_argument('name')
parser.add_argument('time_duration')
parser.add_argument('description')

def roles_list(roles):
    role_list = []
    for role in roles:
        role_list.append(role.name)
    return role_list

class QuizAPI(Resource):
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    #View_Get
    def get(self):
        quizzes = []
        quiz_json = []
        if "Admin" in roles_list(current_user.roles):
            quizzes = Quiz.query.all()
        else:
            quizzes = Quiz.query.filter(
                (Quiz.roles == "User") | (Quiz.roles.like("%User%"))).all()
        for quiz in quizzes:
            this_quiz = {}
            this_quiz["id"] = quiz.id
            this_quiz["time_duration"] = quiz.time_duration
            this_quiz["name"] = quiz.name
            this_quiz["description"] = quiz.description
            #this_quiz["attempted_status"] = quiz.attempted_status
            this_quiz["remarks"] = quiz.remarks
            this_quiz["chapter"] = quiz.chapter_id
            this_quiz["subject"] = quiz.subject_id
            this_quiz["users"] = quiz.user_id
            # If Admin, get all users' attempted statuses
            if "Admin" in roles_list(current_user.roles):
                user_quiz_entries = User_quiz.query.filter_by(quiz_id=quiz.id).all()
            else:
                user_quiz_entries = User_quiz.query.filter_by(quiz_id=quiz.id, user_id=current_user.id).all()

            # Populate attempted_status correctly
            this_quiz["attempted_status"] = [
                {"user_id": entry.user_id, "status": entry.attempted_status}
                for entry in user_quiz_entries
            ]

            quiz_json.append(this_quiz)

        if quiz_json:
            return quiz_json
        
        return{
            "message": "NO QUIZ"
        }, 404
    
        
# Add info__Create
    @auth_required('token')
    @roles_required('Admin')
    def post(self):
        args = parser.parse_args()
        try:
            # Create the quiz
            new_quiz = Quiz(
                name=args['name'],
                time_duration=args['time_duration'],
                description=args['description'],
                user_id=current_user.id  # Admin who created the quiz
            )
            db.session.add(new_quiz)
            db.session.commit()  # Commit first to generate quiz ID

            # Assign the quiz to all users
            users = User.query.all()
            for user in users:
                user_quiz_entry = User_quiz(
                    quiz_id=new_quiz.id,
                    user_id=user.id,
                    attempted_status="Pending"
                )
                db.session.add(user_quiz_entry)

            db.session.commit()  # Commit all user_quiz entries

            return {
                "message": "Quiz Created and Assigned to All Users Successfully"
            }
        except Exception as e:
            return {
                "message": f"Error: {str(e)}"
            }, 400

            
    #update
    @auth_required('token')
    @roles_required('Admin')
    def put(self, quiz_id):
        args=parser.parse_args() # Entire Request Body is stored in the variable args
        quiz = Quiz.query.get(quiz_id) #Only Possible for primary key the get method
        if args['name']==None:
            return{
                'message':'Name is requires'
            },400 
        quiz.name = args['name']
        quiz.time_duration = args['time_duration']
        quiz.description = args['description']
        db.session.commit()
        return{
            "message": "Quiz is Updated Successfully"
        }
    
    #Delete
    @auth_required('token')
    @roles_required('Admin')
    def delete(self, quiz_id):
        quiz = Quiz.query.get(quiz_id)
        if quiz:
            db.session.delete(quiz)
            db.session.commit()
            return{
                "message": "Quiz Deleted Successfully"
            }
        else:
            return{
                "message":"Quiz Not Found"
            },404


api.add_resource(QuizAPI,   '/api/get', 
                            '/api/create_quiz',
                            '/api/update/<int:quiz_id>',
                            '/api/delete/<int:quiz_id>')


