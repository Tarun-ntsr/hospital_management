from fastapi import FastAPI, HTTPException, Depends, Form
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from pydantic import BaseModel

from database import Base, engine, get_db
from models import Patient, Doctor, Appointment

# -------------------
# Pydantic Schemas
# -------------------

class PatientSchema(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    contact_number: str
    address: str | None = None

    class Config:
        orm_mode = True

class DoctorSchema(BaseModel):
    id: int
    name: str
    specialization: str
    contact_number: str
    years_of_experience: int

    class Config:
        orm_mode = True

class AppointmentSchema(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: date
    reason: str | None = None

    class Config:
        orm_mode = True

# -------------------
# App Initialization
# -------------------

Base.metadata.create_all(bind=engine)
app = FastAPI()

# -------------------
# CORS for Next.js frontend
# -------------------

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://your-frontend.vercel.app"],  # add your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------
# PATIENT ROUTES
# -------------------

@app.get("/patients", response_model=List[PatientSchema])
def read_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()

@app.post("/patients", response_model=PatientSchema)
def create_patient(
    name: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    contact_number: str = Form(...),
    address: str = Form(""),
    db: Session = Depends(get_db)
):
    new_patient = Patient(
        name=name, age=age, gender=gender, contact_number=contact_number, address=address
    )
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

@app.put("/patients/{id}", response_model=PatientSchema)
def update_patient(
    id: int,
    name: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    contact_number: str = Form(...),
    address: str = Form(""),
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.id == id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    patient.name = name
    patient.age = age
    patient.gender = gender
    patient.contact_number = contact_number
    patient.address = address
    db.commit()
    db.refresh(patient)
    return patient

@app.delete("/patients/{id}")
def delete_patient(id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    db.delete(patient)
    db.commit()
    return {"message": "Patient deleted successfully"}

# -------------------
# DOCTOR ROUTES
# -------------------

@app.get("/doctors", response_model=List[DoctorSchema])
def read_doctors(db: Session = Depends(get_db)):
    return db.query(Doctor).all()

@app.post("/doctors", response_model=DoctorSchema)
def create_doctor(
    name: str = Form(...),
    specialization: str = Form(...),
    contact_number: str = Form(...),
    years_of_experience: int = Form(...),
    db: Session = Depends(get_db)
):
    new_doctor = Doctor(
        name=name,
        specialization=specialization,
        contact_number=contact_number,
        years_of_experience=years_of_experience
    )
    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor

@app.put("/doctors/{id}", response_model=DoctorSchema)
def update_doctor(
    id: int,
    name: str = Form(...),
    specialization: str = Form(...),
    contact_number: str = Form(...),
    years_of_experience: int = Form(...),
    db: Session = Depends(get_db)
):
    doctor = db.query(Doctor).filter(Doctor.id == id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    doctor.name = name
    doctor.specialization = specialization
    doctor.contact_number = contact_number
    doctor.years_of_experience = years_of_experience
    db.commit()
    db.refresh(doctor)
    return doctor

@app.delete("/doctors/{id}")
def delete_doctor(id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    db.delete(doctor)
    db.commit()
    return {"message": "Doctor deleted successfully"}

# -------------------
# APPOINTMENT ROUTES
# -------------------

@app.get("/appointments", response_model=List[AppointmentSchema])
def read_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()

@app.post("/appointments", response_model=AppointmentSchema)
def create_appointment(
    patient_id: int = Form(...),
    doctor_id: int = Form(...),
    appointment_date: date = Form(...),
    reason: str = Form(""),
    db: Session = Depends(get_db)
):
    new_appointment = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        appointment_date=appointment_date,
        reason=reason
    )
    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)
    return new_appointment

@app.put("/appointments/{id}", response_model=AppointmentSchema)
def update_appointment(
    id: int,
    patient_id: int = Form(...),
    doctor_id: int = Form(...),
    appointment_date: date = Form(...),
    reason: str = Form(""),
    db: Session = Depends(get_db)
):
    appointment = db.query(Appointment).filter(Appointment.id == id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    appointment.patient_id = patient_id
    appointment.doctor_id = doctor_id
    appointment.appointment_date = appointment_date
    appointment.reason = reason
    db.commit()
    db.refresh(appointment)
    return appointment

@app.delete("/appointments/{id}")
def delete_appointment(id: int, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    db.delete(appointment)
    db.commit()
    return {"message": "Appointment deleted successfully"}
