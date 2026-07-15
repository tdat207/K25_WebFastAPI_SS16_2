from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base 

from .employee_project_model import employee_project

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    employees = relationship("Employee", secondary=employee_project, back_populates="projects")