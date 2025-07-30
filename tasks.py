from celery import shared_task
import time
from .models import User_quiz, User, Quiz
import datetime
import csv
from .utils import format_report 
from .mail import send_email
import requests #plural
import json 

@shared_task(ignore_results = False, name = "download_csv_report" )
def csv_report():
    quizzes = User_quiz.query.all()
    csv_file_name = f"quiz_{datetime.datetime.now().strftime("%f")}.csv" #quiz_123456.csv
    with open(f'static/{csv_file_name}','w',newline="") as csvfile:
        sr_no = 1
        quiz_csv = csv.writer(csvfile, delimiter = ',')
        quiz_csv.writerow(['Sr No.', 'Quiz Name', 'User Name', 'Description','Time Duration','Attempted Status', 'Remarks','Score'])
        for q in quizzes:
            user = User.query.get(q.user_id)
            quiz = Quiz.query.get(q.quiz_id)
            this_quiz = [sr_no,quiz.name,user.username, quiz.description,quiz.time_duration, q.attempted_status,q.remarks,q.score]
            quiz_csv.writerow(this_quiz)
            sr_no +=1

    return csv_file_name


@shared_task(ignore_results=False, name="monthly_report")
def monthly_report():
    users = User.query.all()
    for user in users:
        user_data = {
            'username': user.username,
            'email': user.email,
        }
        quizzes = User_quiz.query.filter_by(user_id=user.id).all()
        user_quiz = []
        for userquiz in quizzes:
            quiz = Quiz.query.get(userquiz.quiz_id)

            this_userquiz = {
                "remarks": userquiz.remarks,
                "score": userquiz.score,
                "attempted_status": userquiz.attempted_status,
                "user_name": user.username,
                "quiz_name": quiz.name if quiz else "Unknown",
                "quiz_description": quiz.description if quiz else "Unknown",
                "quiz_time": quiz.time_duration if quiz else "Unknown",
            }
            user_quiz.append(this_userquiz)
        user_data['quizzes'] = user_quiz
        if user_quiz:
            message = format_report('templates/month.html', user_data)
            send_email(user.email, subject="Monthly Activity Report -- Quiz Master", message=message)

    return "Monthly Report Sent"


@shared_task(ignore_results=False, name="Quiz_status")
def quiz_status(username=None):
    users = User.query.all()
    for user in users:
        pending_quizzes = User_quiz.query.filter_by(user_id=user.id, attempted_status="Pending").count()
        if pending_quizzes > 0:
            text = f"Hi {user.username}, you have {pending_quizzes} new quizzes to attempted quiz(es). Please check them out today!"
            response = requests.post("https://chat.googleapis.com/v1/spaces/AAQAujjsXBY/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=9Kzyz9k83Gs_llG8oGEPPmh4jJe8ntTHELyX4smV7hw",headers={'Content-type': 'application/json'}, json={"text": text})
            print(f"Sent to {user.username}: {response.status_code}")
    return "Quiz reminder task completed"

