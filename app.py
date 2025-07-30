from flask import Flask 
from application.database import db 
from application.models import User, Role 
from application.resources import *
from application.config import LocalDevelopmentConfig
from flask_security import Security, SQLAlchemyUserDatastore
from werkzeug.security import generate_password_hash
from application.celery_init import celery_init_app
from celery.schedules import crontab #custom scheduling 
from application.extension import cache


def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    #Flask-Caching configuration with redis
    app.config['CACHE_TYPE'] ='RedisCache'
    app.config['CACHE_DEFAULT_TIMEOUT'] = 300
    db.init_app(app)
    api.init_app(app)
    datastore = SQLAlchemyUserDatastore(db, User, Role)
    app.security = Security(app, datastore)
    cache.init_app(app)
    app.app_context().push()
    return app 

app = create_app()
celery = celery_init_app(app)
celery.autodiscover_tasks()

with app.app_context():
    db.create_all() #will create database only if it doesnt exist. 
    
    app.security.datastore.find_or_create_role(name = "Admin", description = "Quiz Master")
    app.security.datastore.find_or_create_role(name = "User", description = "General User")
    db.session.commit()

    if not app.security.datastore.find_user(email="user0@admin.com"):
        app.security.datastore.create_user(email = "user0@admin.com",
                                           username = "admin01",
                                           password = generate_password_hash("1234"),
                                           roles = ['Admin'],
                                           full_name = "Admin01",
                                           qualification="Admin Qualification",
                                           dob = "2001-01-01")

    if not app.security.datastore.find_user(email="user0@user.com"):
        app.security.datastore.create_user(email = "user0@user.com",
                                           username = "user01",
                                           password = generate_password_hash("1234"),
                                           full_name = "User01",
                                           dob = "2001-01-01",
                                           qualification="User Qualification",
                                           roles = ['User'])
    db.session.commit()

from application.routes import *

@celery.on_after_finalize.connect
def setup_monthly_task(sender, **kwargs):
    sender.add_periodic_task(
        crontab(minute ='*/2'), #for demonstration only, if not monthly set up is crontab(0,0,day_of_month='2')
        monthly_report.s(),
    )

@celery.on_after_finalize.connect
def setup_daily_task(sender, **kwargs):
    sender.add_periodic_task(
        crontab(minute ='*/2'), #for demonstration only, if not daily evening set up is crontab(hour=18)
        quiz_status.s(),
    )


if __name__ == '__main__':
    app.run()