from Doctor import Doctor


class Admin:
    """A class that deals with the Admin operations"""
    
    def __init__(self, username, password, address=''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """
        self.__username = username
        self.__password = password
        self.__address = address

    def view(self, a_list):
        """Print a list"""
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self):
        """Handle login"""
        print("-----Login-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')

        # check if the username and password match the registered ones
        #ToDo1
        if username == self.__username and password == self.__password:
            return True
        else:
            return False

    def find_index(self, index, a_list):
        """Check if index exists in list"""
        if 0 <= index < len(a_list):
            return True
        else:
            return False

    def get_doctor_details(self):
        """Get the details needed to add a doctor"""
        #ToDo2
        first_name = input("Enter doctor's first name: ")
        surname = input("Enter doctor's surname: ")
        speciality = input("Enter doctor's speciality: ")
        return first_name, surname, speciality

    def doctor_management(self, doctors):
        """Manage doctors - register, view, update, delete"""
        print("-----Doctor Management-----")
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        #ToDo3
        op = input("Input: ")

        # Register
        if op == '1':
            print("-----Register-----")
            print('Enter the doctor\'s details:')
            #ToDo4
            first_name, surname, speciality = self.get_doctor_details()

            # Check if doctor already exists
            name_exists = False
            for doctor in doctors:
                if doctor.get_first_name().lower() == first_name.lower() and \
                   doctor.get_surname().lower() == surname.lower():
                    #ToDo5
                    name_exists = True
                    break

            if name_exists:
                print('Doctor already exists.')
                return

            #ToDo6
            doctors.append(Doctor(first_name, surname, speciality))
            print('Doctor registered.')

        # View
        elif op == '2':
            print("-----List of Doctors-----")
            #ToDo7
            self.view(doctors)

        # Update
        elif op == '3':
            while True:
                print("-----Update Doctor's Details-----")
                print('ID |          Full name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    if self.find_index(index, doctors):
                        break
                    else:
                        print("Doctor not found")
                except ValueError:
                    print('The ID entered is incorrect')

            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')
            op = int(input('Input: '))

            #ToDo8
            if op == 1:
                new_first_name = input("Enter the new first name: ")
                doctors[index].set_first_name(new_first_name)
            elif op == 2:
                new_surname = input("Enter the new surname: ")
                doctors[index].set_surname(new_surname)
            elif op == 3:
                new_speciality = input("Enter the new speciality: ")
                doctors[index].set_speciality(new_speciality)
            else:
                print("Invalid option")

        # Delete
        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

            doctor_index = input('Enter the ID of the doctor to be deleted: ')
            #ToDo9
            try:
                doctor_index = int(doctor_index) - 1
                if self.find_index(doctor_index, doctors):
                    doctors.pop(doctor_index)
                    print("Doctor deleted")
                else:
                    print('The id entered is incorrect')
            except ValueError:
                print('The id entered is incorrect')
        else:
            print('Invalid operation chosen. Check your spelling!')

    def view_patient(self, patients):
        """Print a list of patients"""
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor\'s Full Name      | Age |    Mobile     | Postcode ')
        #ToDo10
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        """Allow the admin to assign a doctor to a patient"""
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor\'s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            patient_index = int(patient_index) - 1

            if not self.find_index(patient_index, patients):
                print('The id entered was not found.')
                return
        except ValueError:
            print('The id entered is incorrect')
            return

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms()

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            doctor_index = int(doctor_index) - 1

            if self.find_index(doctor_index, doctors):
                # Remove patient from old doctor if assigned
                old_doctor_name = patients[patient_index].get_doctor()
                if old_doctor_name != 'None':
                    for doctor in doctors:
                        if doctor.full_name() == old_doctor_name:
                            doctor.remove_patient(patients[patient_index])
                            break

                # Link patient to new doctor
                #ToDo11
                patients[patient_index].link(doctors[doctor_index].full_name())
                doctors[doctor_index].add_patient(patients[patient_index])
                print('The patient is now assigned to the doctor.')
            else:
                print('The id entered was not found.')
        except ValueError:
            print('The id entered is incorrect')

    def view_family_groups(self, patients):
        """Display patients grouped by family"""
        print("-----Family Groups-----")

        families = {}
        for patient in patients:
            fid = patient.get_family_id()
            if fid:
                families.setdefault(fid, []).append(patient)

        if not families:
            print("No family groups found.")
            return

        for fid, members in families.items():
            print(f"\nFamily ID: {fid}")
            for p in members:
                print(f" - {p.full_name()}")

    def relocate_patient(self, patients, doctors):
        """Relocate patient to another doctor"""
        print("-----Relocate Patient-----")

        self.view(patients)
        try:
            p_index = int(input("Enter patient ID: ")) - 1
            if not self.find_index(p_index, patients):
                print("Invalid patient ID")
                return
        except ValueError:
            print("Invalid input")
            return

        print("-----Doctors-----")
        self.view(doctors)

        try:
            d_index = int(input("Enter new doctor ID: ")) - 1
            if not self.find_index(d_index, doctors):
                print("Invalid doctor ID")
                return
        except ValueError:
            print("Invalid input")
            return

        # Remove from old doctor
        old_doctor_name = patients[p_index].get_doctor()
        for doctor in doctors:
            if doctor.full_name() == old_doctor_name:
                doctor.remove_patient(patients[p_index])
                break

        # Assign to new doctor
        patients[p_index].link(doctors[d_index].full_name())
        doctors[d_index].add_patient(patients[p_index])

        print("Patient relocated successfully.")

    def management_report(self, doctors, patients):
        """Display management report with statistics"""
        print("\n" + "="*60)
        print("          MANAGEMENT REPORT")
        print("="*60)
        
        print(f"\nTotal doctors in system: {len(doctors)}")
        print(f"Total active patients: {len(patients)}")

        print("\n--- Patients per Doctor ---")
        for doctor in doctors:
            print(f"{doctor.full_name():30} : {len(doctor.get_patients())} patients")

        # Illness distribution
        illness_count = {}
        for patient in patients:
            illness = patient.get_illness()
            if illness:
                illness_count[illness] = illness_count.get(illness, 0) + 1

        print("\n--- Patients by Illness Type ---")
        if illness_count:
            for illness, count in illness_count.items():
                print(f"{illness:20} : {count} patients")
        else:
            print("No illness data recorded")

        # Appointments per month
        print("\n--- Appointments per Doctor per Month ---")
        for doctor in doctors:
            monthly = doctor.appointments_per_month()
            if monthly:
                print(f"\nDr. {doctor.full_name()}:")
                for month, count in sorted(monthly.items()):
                    print(f"  Month {month}: {count} appointments")

    def discharge_patient(self, patients, discharge_patients):
        """Allow the admin to discharge a patient"""
        print("-----Discharge Patient-----")
        patient_index = input('Please enter the patient ID: ')

        #ToDo12
        try:
            patient_index = int(patient_index) - 1
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return

            discharged_patient = patients.pop(patient_index)
            discharge_patients.append(discharged_patient)
            print('Patient discharged successfully.')
        except ValueError:
            print('The id entered is incorrect')

    def view_discharge(self, discharged_patients):
        """Print the list of all discharged patients"""
        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor\'s Full Name      | Age |    Mobile     | Postcode ')
        #ToDo13
        self.view(discharged_patients)

    def update_details(self):
        """Update admin username, password and address"""
        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))

        if op == 1:
            #ToDo14
            new_username = input('Enter the new username: ')
            self.__username = new_username
        elif op == 2:
            password = input('Enter the new password: ')
            if password == input('Enter the new password again: '):
                self.__password = password
        elif op == 3:
            #ToDo15
            new_address = input('Enter the new address: ')
            self.__address = new_address
        else:
            #ToDo16
            print('Invalid option selected')

    def illness_chart(self, patients):
        """Display illness distribution chart"""
        print("\n" + "="*60)
        print("     ILLNESS DISTRIBUTION CHART")
        print("="*60)

        illness_count = {}
        for p in patients:
            illness = p.get_illness()
            if illness:
                illness_count[illness] = illness_count.get(illness, 0) + 1

        if not illness_count:
            print("No illness data available")
            return

        # Find max count for scaling
        max_count = max(illness_count.values())
        
        for illness, count in sorted(illness_count.items()):
            bar = '█' * count
            percentage = (count / len(patients)) * 100
            print(f"{illness:20} | {bar} ({count} patients, {percentage:.1f}%)")