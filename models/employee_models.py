from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

from .employee_project_model import employee_project

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
 
    employees = relationship("Employee", back_populates="department")

class Device(Base):
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)

    employee_id = Column(Integer, ForeignKey("employees.id", ondelete="CASCADE"), unique=True)
    employee = relationship("Employee", back_populates="device")


class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
 
    department_id = Column(Integer, ForeignKey("departments.id", ondelete="SET NULL"))
    department = relationship("Department", back_populates="employees")
    
    device = relationship("Device", back_populates="employee", uselist=False)
    
    projects = relationship("Project", secondary=employee_project, back_populates="employees")