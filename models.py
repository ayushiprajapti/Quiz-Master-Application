from .database import db
from flask_security import UserMixin, RoleMixin

class User(db.Model, UserMixin):
    #required for flask security, authorization and authentication
    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String, unique = True, nullable = False)
    username = db.Column(db.String, unique = True, nullable = False)
    password = db.Column(db.String, nullable = False)
    full_name = db.Column(db.String, nullable = False)
    dob = db.Column(db.String, nullable = False)
    fs_uniquifier = db.Column(db.String, unique = True, nullable = False) #Token generation for identification of the user. Bcz we are creating API's
    active = db.Column(db.Boolean, nullable = False) #For more admin functions, similar to block unblock or flagging 
    roles = db.relationship('Role', backref = "bearer", secondary = 'user_roles')
    quiz = db.relationship('Quiz', backref = "users", secondary = 'user_quiz')
    qualification = db.Column(db.String, nullable = True)

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.Text)
    
#many-to-many
class UserRoles(db.Model): #flask sqlalchemy will convert this name into the table name as user_roles
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))

class User_quiz(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    attempted_status = db.Column(db.String, nullable = False, default = 'Pending')
    remarks=db.Column(db.String, nullable = True)
    score=db.Column(db.Integer, nullable=True)

''''
class User_Score(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    score_id = db.Column(db.Integer, db.ForeignKey('score.id'))
'''

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.String, nullable = True)
    chapter = db.relationship('Chapter', backref = "subject_chapters")
    quiz = db.relationship('Quiz', backref = "subject_quizzes")

class Chapter(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'))
    quizzes = db.relationship('Quiz', backref = "chapter_quizzes")
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.String, nullable = True)

class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    chapter_id = db.Column(db.Integer, db.ForeignKey('chapter.id'))
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'))
    user_id= db.Column(db.Integer, db.ForeignKey('user.id'))
    time_duration = db.Column(db.Integer, nullable = False)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.String, nullable = True)
    question = db.relationship('Question', backref = "quiz_questions")
    roles = db.Column(db.String, nullable=False, default="User")

class Question(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'))
    question_statement = db.Column(db.String, unique = True, nullable = False)
    option_1 = db. Column(db.String, nullable = False)
    option_2 = db. Column(db.String, nullable = False)
    option_3 = db. Column(db.String, nullable = False)
    option_4= db. Column(db.String, nullable = False)
    correct_answer=db.Column(db.String,nullable = False)

class Score(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    total_scored = db.Column(db.Integer, nullable=False)
    user = db.relationship('User', backref='scores')

class User_answers(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    selected_answer = db.Column(db.String, nullable=False) 
    is_correct = db.Column(db.Boolean, default=False)