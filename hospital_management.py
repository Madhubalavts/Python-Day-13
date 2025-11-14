class Doctor:
    def __init__(self, name, specialization, timing):
        self.name = name
        self.specialization = specialization
        self.timing = timing


class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease


class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, name, specialization, timing):
        self.doctors.append(Doctor(name, specialization, timing))
        print(f"Doctor {name} added!")

    def register_patient(self, name, age, disease):
        self.patients.append(Patient(name, age, disease))
        print(f"Patient {name} registered!")

    def book_appointment(self, patient_name, doctor_name):
        patient = next((p for p in self.patients if p.name == patient_name), None)
        doctor = next((d for d in self.doctors if d.name == doctor_name), None)
        if patient and doctor:
            self.appointments.append((patient, doctor))
            print(f"Appointment booked: {patient.name} with Dr. {doctor.name}")
        else:
            print("Doctor or patient not found!")

    def show_doctors(self):
        print("\n--- Doctors ---")
        for d in self.doctors:
            print(f"Dr. {d.name} - {d.specialization} ({d.timing})")

    def show_appointments(self):
        print("\n--- Appointments ---")
        for p, d in self.appointments:
            print(f"{p.name} with Dr. {d.name}")


# 💻 Example use:
hospital = Hospital()

hospital.add_doctor("Alice", "Cardiologist", "10AM - 2PM")
hospital.add_doctor("Bob", "Dermatologist", "2PM - 6PM")

hospital.register_patient("John", 30, "Chest Pain")
hospital.register_patient("Emma", 25, "Skin Allergy")

hospital.book_appointment("John", "Alice")
hospital.book_appointment("Emma", "Bob")

hospital.show_doctors()
hospital.show_appointments()
