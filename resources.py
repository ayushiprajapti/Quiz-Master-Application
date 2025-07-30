from flask_restful import Api, Resource, reqparse
from .models import *
from flask_security import auth_required, roles_required, roles_accepted, current_user
from .utils import roles_list
from application.extension import cache
api = Api()

#request body for admin
quiz_parser=reqparse.RequestParser()
quiz_parser.add_argument('name')
quiz_parser.add_argument('time_duration')
quiz_parser.add_argument('description')
quiz_parser.add_argument('subject_id'),
quiz_parser.add_argument('chapter_id')

question_parser=reqparse.RequestParser()
question_parser.add_argument('question_statement')
question_parser.add_argument('option_1')
question_parser.add_argument('option_2')
question_parser.add_argument('option_3')
question_parser.add_argument('option_4')
question_parser.add_argument('correct_answer')
question_parser.add_argument('quiz_id')

chapter_parser=reqparse.RequestParser()
chapter_parser.add_argument('name')
chapter_parser.add_argument('description')
chapter_parser.add_argument('subject_id')

subject_parser=reqparse.RequestParser()
subject_parser.add_argument('name')
subject_parser.add_argument('description')

User_quiz_parser=reqparse.RequestParser()
User_quiz_parser.add_argument('attempted_status')
User_quiz_parser.add_argument('remarks')
User_quiz_parser.add_argument('score')


#Quiz API
class QuizAPI(Resource):
    #@cache.cached(timeout=300,key_prefix='quiz_data')  ## caching
    #View_Get
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    def get(self,chapter_id=None):
        quizzes = []
        quiz_json = []
        if "Admin" in roles_list(current_user.roles):
            quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
        else:
            if not chapter_id:
                return{"message":"Chapter ID is required"},400
            quizzes = Quiz.query.filter(
                ((Quiz.roles == "User") | (Quiz.roles.like("%User%"))) & (Quiz.chapter_id == chapter_id)).all()
        for quiz in quizzes:
            this_quiz = {}
            this_quiz["id"] = quiz.id
            this_quiz["time_duration"] = quiz.time_duration
            this_quiz["name"] = quiz.name
            this_quiz["description"] = quiz.description
            this_quiz["chapter"] = quiz.chapter_id
            this_quiz["subject"] = quiz.subject_id
            # If Admin, get all users' attempted statuses
            if "Admin" in roles_list(current_user.roles):
                user_quiz_entries = User_quiz.query.filter_by(quiz_id=quiz.id).all()
            else:
                user_quiz_entries = User_quiz.query.filter_by(quiz_id=quiz.id, user_id=current_user.id).all()
            # Populate attempted_status correctly
            this_quiz["user_info"] = [{"user_id": entry.user_id, "status": entry.attempted_status,  "remarks": entry.remarks}for entry in user_quiz_entries]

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
        args = quiz_parser.parse_args()
        try:
            # Create the quiz
            new_quiz = Quiz(
                name=args['name'],
                time_duration=args['time_duration'],
                description=args['description'],
                subject_id=args['subject_id'],
                chapter_id=args['chapter_id'],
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
        args=quiz_parser.parse_args() # Entire Request Body is stored in the variable args
        quiz = Quiz.query.get(quiz_id) #Only Possible for primary key the get method
        if args['name']==None:
            return{
                'message':'Name is required'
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

#QuestionApi
class QuestionAPI(Resource):
    #@cache.cached(timeout=300,key_prefix='question_data')
    #View_Get
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    def get(self,quiz_id=None):
        questions = []
        questions_json = []

        if quiz_id is None:
            return {"message": "Quiz ID required"}, 400
        questions = Question.query.filter_by(quiz_id=quiz_id).all()

        for question in questions:
            this_question = {}
            this_question["id"] = question.id
            this_question['quiz_id']=question.quiz_id
            this_question["question_statement"] = question.question_statement
            this_question["option_1"] = question.option_1
            this_question["option_2"] = question.option_2
            this_question["option_3"] = question.option_3
            this_question["option_4"] = question.option_4
            if "Admin" in roles_list(current_user.roles):
                this_question["correct_answer"] = question.correct_answer
            else:
                this_question["correct_answer"]=None
            questions_json.append(this_question)

        if questions_json:
            return questions_json
        
        return{
            "message": "NO Questions"
        }, 404


    # Add info__Create
    @auth_required('token')
    @roles_required('Admin')
    def post(self):
        args = question_parser.parse_args()
        try:
            # Create the question
            new_question = Question(
                question_statement=args['question_statement'],
                option_1=args['option_1'],
                option_2=args['option_2'],
                option_3=args['option_3'],
                option_4=args['option_4'],
                correct_answer=args['correct_answer'],
                quiz_id=args['quiz_id']
            )
            db.session.add(new_question)
            db.session.commit()  # Commit first to generate question ID
            return{
            "message": "Question Created Successfully"
             }

        except Exception :
            return {
                "message": "Question Not Created"
            }, 400
        
    #update
    @auth_required('token')
    @roles_required('Admin')
    def put(self, question_id):
        args=question_parser.parse_args() # Entire Request Body is stored in the variable args
        question = Question.query.get(question_id) #Only Possible for primary key the get method
        if not question:
            return {"message": "Question not found"}, 404

        if args['question_statement'] is None:
            return {"message": "Question statement is required"}, 400
        question.question_statement = args['question_statement']
        question.option_1 = args['option_1']
        question.option_2 = args['option_2']
        question.option_3 = args['option_3']
        question.option_4 = args['option_4']
        question.correct_answer = args['correct_answer']
        db.session.commit()
        return{
            "message": "Question is Updated Successfully"
        }
    
    #Delete
    @auth_required('token')
    @roles_required('Admin')
    def delete(self, question_id):
        question = Question.query.get(question_id)
        if question:
            db.session.delete(question)
            db.session.commit()
            return{
                "message": "Question Deleted Successfully"
            }
        else:
            return{
                "message":"Question Not Found"
            },404   
        


#SubjectApi
class SubjectAPI(Resource):
    #@cache.cached(timeout=300,key_prefix='subject_data')
    #View_Get
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    def get(self):
        subjects = Subject.query.all()
        subjects_json = []
        for subject in subjects:
            this_subject = {}
            this_subject["id"] = subject.id
            this_subject['name']=subject.name
            this_subject["description"] = subject.description
            subjects_json.append(this_subject)
        if subjects_json:
            return subjects_json
        
        return{
            "message": "NO Subjects"
        }, 404
    
    # Add info__Create
    @auth_required('token')
    @roles_required('Admin')
    def post(self):
        args = subject_parser.parse_args()
        print(args)
        try:
            # Create the subject
            new_subject = Subject(
                name=args['name'],
                description=args['description']
            )
            db.session.add(new_subject)
            db.session.commit()  # Commit first to generate quiz ID
            return{
            "message": "Subject Created Successfully"
             }

        except Exception :
            return {
                "message": "Subject Not Created"
            }, 400

    #update
    @auth_required('token')
    @roles_required('Admin')
    def put(self, subject_id):
        args=subject_parser.parse_args() # Entire Request Body is stored in the variable args
        subject = Subject.query.get(subject_id) #Only Possible for primary key the get method
        if not subject:
            return {"message": "Subject not found"}, 404
        if args['name'] is None:
            return {"message": "Subject name is required"}, 400
        subject.name = args['name']
        subject.description = args['description']
        db.session.commit()
        return{
            "message": "Subject is Updated Successfully"
        }

    #Delete
    @auth_required('token')
    @roles_required('Admin')
    def delete(self, subject_id):
        subject = Subject.query.get(subject_id)
        if subject:
            db.session.delete(subject)
            db.session.commit()
            return{
                "message": "Subject Deleted Successfully"
            }
        else:
            return{
                "message":"Subject Not Found"
            },404 


#ChapterApi
class ChapterAPI(Resource):
    #@cache.cached(timeout=300,key_prefix='chapter_data')
    #View_Get
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    def get(self,subject_id=None):
        chapters= []
        chapters_json = []
        if subject_id:  
           chapters = Chapter.query.filter_by(subject_id=subject_id).all()
        else:  
           chapters = Chapter.query.all()
        for chapter in chapters:
            this_chapter = {}
            this_chapter["id"] = chapter.id
            this_chapter['subject_id']=chapter.subject_id
            this_chapter["name"] = chapter.name
            this_chapter["description"] = chapter.description
            chapters_json.append(this_chapter)
        if chapters_json:
            return chapters_json
        
        return{
            "message": "No Chapter"
        }, 404


    # Add info__Create
    @auth_required('token')
    @roles_required('Admin')
    def post(self):
        args = chapter_parser.parse_args()
        try:
            # Create the chapter
            new_chapter = Chapter(
                name=args['name'],
                description=args['description'],
                subject_id=args['subject_id']
            )
            db.session.add(new_chapter)
            db.session.commit()  # Commit first to generate question ID
            return{
            "message": "Chapter Created Successfully"
             }

        except Exception :
            return {
                "message": "Chapter Not Created"
            }, 400
        
    #update
    @auth_required('token')
    @roles_required('Admin')
    def put(self, chapter_id):
        args=chapter_parser.parse_args() # Entire Request Body is stored in the variable args
        chapter = Chapter.query.get(chapter_id) #Only Possible for primary key the get method
        if not chapter:
            return {"message": "Chapter not found"}, 404

        if args['name'] is None:
            return {"message": "Chapter statement is required"}, 400
        chapter.name = args['name']
        chapter.description = args['description']
        db.session.commit()
        return{
            "message": "Chapter is Updated Successfully"
        }
    
    #Delete
    @auth_required('token')
    @roles_required('Admin')
    def delete(self, chapter_id):
        chapter = Chapter.query.get(chapter_id)
        if chapter:
            db.session.delete(chapter)
            db.session.commit()
            return{
                "message": "Chapter Deleted Successfully"
            }
        else:
            return{
                "message":"Chapter Not Found"
            },404 


class UserQuizAPI(Resource):
    @auth_required('token')
    @roles_accepted('User', 'Admin')
    def get(self):
        user_quiz= User_quiz.query.all()
        user_quiz_json = []
        for userquiz in user_quiz:
            this_userquiz = {}
            this_userquiz["id"] = userquiz.id
            this_userquiz['user_id']=userquiz.user_id
            this_userquiz['quiz_id']=userquiz.quiz_id
            this_userquiz["remarks"] = userquiz.remarks
            this_userquiz["score"] = userquiz.score
            this_userquiz["attempted_status"] = userquiz.attempted_status
            user = User.query.get(userquiz.user_id)
            quiz = Quiz.query.get(userquiz.quiz_id)
            this_userquiz["user_name"] = user.username if user else "Unknown"
            this_userquiz["quiz_name"] = quiz.name if quiz else "Unknown"
            user_quiz_json.append(this_userquiz)
        if user_quiz_json:
            return user_quiz_json
        
        return{
            "message": "No User Quiz"
        }, 404
          
api.add_resource(UserQuizAPI, '/api/get')

api.add_resource(QuizAPI,   '/api/quiz',
                            "/api/quiz/<int:chapter_id>",#User get 
                            '/api/create_quiz',
                            '/api/update/<int:quiz_id>',
                            '/api/delete/<int:quiz_id>')

api.add_resource(QuestionAPI,   "/api/questions",
                                "/api/questions/<int:quiz_id>",#User get 1
                                "/api/create_question",
                                "/api/update_question/<int:question_id>",
                                "/api/delete_question/<int:question_id>")

api.add_resource(ChapterAPI,"/api/chapters",
                            '/api/chapters/<int:subject_id>',
                            "/api/create_chapter",
                            "/api/update_chapter/<int:chapter_id>",
                            "/api/delete_chapter/<int:chapter_id>")

api.add_resource(SubjectAPI,"/api/subject",
                             "/api/create_subject",
                             "/api/update_subject/<int:subject_id>",
                             "/api/delete_subject/<int:subject_id>")

