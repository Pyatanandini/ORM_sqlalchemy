from sqlalchemy import (Column,
                        Integer,
                        String,
                        Float,
                        VARCHAR)
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base() 
class IMDB(Base):
    __tablename__ = 'imdb_storage_two'
    _id = Column(Integer, primary_key = True, autoincrement=True)
    IMDB_id = Column(VARCHAR(100))
    genre = Column(VARCHAR(200))
    director = Column(VARCHAR(100))
    name = Column(VARCHAR(100))
    imdb_score = Column(Float)
    popularity = Column(Float)
   

