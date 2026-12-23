class Patient:
    def __init__(self,name,age,mobile):
        self.name=name
        self.age=age
        self.mobile=mobile

class Hospital:
    def __init__(self,patient,patient_id,room_number):
        self.patient=patient
        self.patient_id=patient_id
        self.room_number=room_number

    def admit_patient(self):
        print("Patient admitted successfully")

        print("Name:",self.patient.name)
        print("Age:",self.patient.age)
        print("Mobile:",self.patient.mobile)
        print("Patient ID:",self.patient_id)
        print("Room Number:",self.room_number)

patient1=Patient("Riya",25,"2344534566")
hospital1=Hospital(patient1,101,205)
hospital1.admit_patient()
