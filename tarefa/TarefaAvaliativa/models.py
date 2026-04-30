from sqlalchemy import Column,  Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Tarefa(Base):
    __tablename__ = 'tarefas'

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    descricao = Column(Text, nullable=True)