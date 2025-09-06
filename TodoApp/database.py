from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#DB_PATH = os.path.join(BASE_DIR, "todosapp.db")

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:iamoxide@localhost/TodoApplicationDatabase'
 
engine = create_engine(SQLALCHEMY_DATABASE_URL)
 
sessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
 
Base=declarative_base()