from sqlalchemy import create_engine, Column, Float, Integer
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()
engine = create_engine("sqlite:///runs.db")
Session = sessionmaker(bind=engine)

class Run(Base):
    __tablename__ = "runs"
    id = Column(Integer, primary_key=True)
    fitness = Column(Float)

Base.metadata.create_all(engine)
