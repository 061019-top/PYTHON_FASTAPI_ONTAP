from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()
class ClassTeam(Base):
    __tablename__ = 'teams'
    id = Column(Integer,primary_key=True, autoincrement=True)
    country_name = Column(String)
    coach_name =  Column(String)
    group_name = Column(String)
    points = Column(Integer)