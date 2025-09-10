from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# Patient model
class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)
    contact_number = Column(String(15), nullable=False)
    address = Column(String(255), nullable=True)

# Doctor model
class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=False)
    contact_number = Column(String(15), nullable=False)
    years_of_experience = Column(Integer, nullable=False)

# Appointment model
class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    appointment_date = Column(Date, nullable=False)
    reason = Column(String(255), nullable=True)

    # Relationships (optional, for easy ORM queries)
    patient = relationship("Patient", backref="appointments")
    doctor = relationship("Doctor", backref="appointments")
