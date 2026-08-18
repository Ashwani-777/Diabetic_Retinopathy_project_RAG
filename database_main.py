print("🔥 DATABASE_MAIN FILE LOADED 🔥")
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

from database.db_connection import conn, cursor

app = FastAPI()

class PatientSignup(BaseModel):
    name: str
    email: EmailStr
    password: str
    age: int

@app.post("/patient/signup")
def signup(patient: PatientSignup):

    query = """
    INSERT INTO patients(name, email, password, age)
    VALUES(%s, %s, %s, %s)
    """

    values = (
        patient.name,
        patient.email,
        patient.password,
        patient.age
    )

    cursor.execute(query, values)

    conn.commit()

    return {
        "message": "Patient Registered Successfully"
    }
class PatientLogin(BaseModel):
    email: EmailStr
    password: str
    
@app.post("/patient/signin")
def login(patient: PatientLogin):

    query = """
    SELECT * FROM patients
    WHERE email = %s AND password = %s
    """

    values = (patient.email, patient.password)

    cursor.execute(query, values)
    user = cursor.fetchone()

    if user:
        return {
            "message": "Login Successful",
            "user": {
                "id": user[0],
                "name": user[1],
                "email": user[2],
                "age": user[4]
            }
        }
    else:
        return {
            "message": "Invalid credentials"
        }
for route in app.routes:
    print("ROUTE:", route.path)
