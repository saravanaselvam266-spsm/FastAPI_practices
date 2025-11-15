from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# from database_models import Base 

db_url = "postgresql://postgres:AcademyRootPassword@localhost:5432/API_practices"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush =False, bind = engine)

# Base.metadata.create_all(bind=engine)