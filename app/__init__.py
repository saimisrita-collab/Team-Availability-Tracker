from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from dotenv import load_dotenv
from config import Config
load_dotenv()
db=SQLAlchemy()
limiter=Limiter(key_func=get_remote_address,default_limits=["300 per hour"])
def create_app(test_config=None):
 app=Flask(__name__,instance_relative_config=True); app.config.from_object(Config)
 if test_config: app.config.update(test_config)
 db.init_app(app); limiter.init_app(app)
 from app.routes import bp
 app.register_blueprint(bp)
 with app.app_context():
  db.create_all()
  from app.seed import seed
  seed()
 return app
