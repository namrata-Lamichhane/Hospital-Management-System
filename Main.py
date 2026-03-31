# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient


def load_discharged_patients(filename):
    """Load discharged patients from file"""
    discharged = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                patient = Patient.from_file_string(line)
                if patient:
                    discharged.append(patient)
    except FileNotFoundError:
        pass
    return discharged


def load_patients(filename):
    """Load patients from file with initial data"""
    # Initial patient data (fixed address parameter order)
    patients = [
        Patient('Sara', 'Smith', 20, '07012345678', '123 Main St', 'B1 234', illness='Cold', family_id='F1'),
        Patient('Mike', 'Jones', 37, '07555551234', '456 Oak Ave', 'L2 2AB', illness='Flu', family_id='F2'),
        Patient('David', 'Smith', 15, '07123456789', '123 Main St', 'C1 ABC', illness='Cold', family_id='F1'),
        Patient('Namrata', 'Lamichhane', 28, '07987654321', '789 Elm St', 'E2 7GH', illness='Fever', family_id='F3'),
        Patient('Aakriti', 'Negi', 45, '07888881234', '321 Pine Rd', 'M3 4QW', illness='Headache', family_id='F4'),
        Patient('Sabu', 'Shrestha', 32, '07777771234', '654 Maple Dr', 'N1 9AA', illness='Headache', family_id='F4'),
        Patient('Daniel', 'Thakuri', 54, '07666661234', '987 Cedar Ln', 'S4 8PL', illness='Back Pain', family_id='F5')
    ]

    # Load additional patients from file
    try:
        with open(filename, 'r') as file:
            for line in file:
                patient = Patient.from_file_string(line)
                if patient:
                    patients.append(patient)
                    
    except FileNotFoundError:
        pass
    
    return patients


def save_patients(filename, patients):
    """Save patients to file"""
    with open(filename, 'w') as file:
        for patient in patients:
            file.write(patient.to_file_string())


def save_discharged_patients(filename, patients):
    """Save discharged patients to file"""
    with open(filename, 'w') as file:
        for patient in patients:
            file.write(patient.to_file_string())


def main():
    """Main function to run the hospital management system"""

    # Initialize admin
    admin = Admin('admin', '123', 'B1 1AB')
    
    # Initialize doctors
    doctors = [
        Doctor('John', 'Smith', 'Internal Med.'),
        Doctor('Jone', 'Smith', 'Pediatrics'),
        Doctor('Prakash', 'Bhujel', 'Cardiology'),
        Doctor('Shree', 'Shrestha', 'Neurology'),
        Doctor('Sarita', 'Sapkota', 'Orthopedics'),
    ]

    # Add appointments for doctors
    doctors[0].add_appointment("2026-01-15 General Checkup")
    doctors[0].add_appointment("2026-02-10 Follow-up Visit")
    doctors[0].add_appointment("2026-01-28 Blood Test Review")
    doctors[1].add_appointment("2026-01-20 Child Vaccination")
    doctors[1].add_appointment("2026-02-05 Growth Check")
    doctors[2].add_appointment("2026-03-05 Heart Review")
    doctors[2].add_appointment("2026-01-18 ECG Test")
    doctors[3].add_appointment("2026-02-15 Neurological Exam")

    # Load patients
    patients = load_patients('patients.txt')
    discharged_patients = load_discharged_patients('discharges.txt')

    # Re-link patients to doctors after loading
    for patient in patients:
        doctor_name = patient.get_doctor()
        if doctor_name != 'None':
            for doctor in doctors:
                if doctor.full_name() == doctor_name:
                    doctor.add_patient(patient)
                    break

    # Login loop
    print("\n" + "="*60)
    print("     HOSPITAL MANAGEMENT SYSTEM")
    print("="*60)
    
    while True:
        if admin.login():
            running = True
            print("\nLogin successful! Welcome Admin.\n")
            break
        else:
            print('Incorrect username or password. Please try again.\n')

    # Main menu loop
    while running:
        print("\n" + "="*60)
        print("                    MAIN MENU")
        print("="*60)
        print(' 1 - Register/view/update/delete doctor')
        print(' 2 - View patients')
        print(' 3 - View discharged patients')
        print(' 4 - Assign doctor to a patient')
        print(' 5 - Relocate patient to another doctor')
        print(' 6 - View family groups')
        print(' 7 - View illness chart')
        print(' 8 - View management report (with diagrams)')
        print(' 9 - Update admin details')
        print(' 10 - Quit')
        print("="*60)

        op = input('Option: ')

        if op == '1':
            # Doctor management
            #ToDo1
            admin.doctor_management(doctors)

        elif op == '2':
            # View patients
            #ToDo2
            admin.view_patient(patients)

            while True:
                op = input('\nDo you want to discharge a patient? (Y/N): ').lower()
                if op in ['yes', 'y']:
                    #ToDo3
                    admin.discharge(patients, discharged_patients)
                elif op in ['no', 'n']:
                    break
                else:
                    print('Please answer by yes or no.')

        elif op == '3':
            # View discharged patients
            #ToDo4
            admin.view_discharge(discharged_patients)

        elif op == '4':
            # Assign doctor to patient
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == '5':
            # Relocate patient
            admin.relocate_patient(patients, doctors)

        elif op == '6':
            # View family groups
            admin.view_family_groups(patients)

        elif op == '7':
            # View illness chart
            admin.illness_chart(patients)

        elif op == '8':
            # View management report
            admin.management_report(doctors, patients)

        elif op == '9':
            # Update admin details
            admin.update_details()

        elif op == '10':
            # Quit and save
            #ToDo5
            print("\nSaving data...")
            save_patients('patients.txt', patients)
            save_discharged_patients('discharges.txt', discharged_patients)
            print("Data saved successfully.")
            print("Thank you for using Hospital Management System!")
            running = False

        else:
            print('Invalid option. Please try again.')


if __name__ == '__main__':
    main()