class Doctor:
    """A class that deals with the Doctor operations"""

    def __init__(self, first_name, surname, speciality):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            speciality (string): Doctor`s speciality
        """

        self.__first_name = first_name
        self.__surname = surname
        self.__speciality = speciality
        self.__patients = []
        self.__appointments = []

    
    def full_name(self) :
        #ToDo1
        return self.__first_name + " " + self.__surname

    def get_first_name(self) :
        #ToDo2
        return self.__first_name

    def set_first_name(self, new_first_name):
        #ToDo3
        self.__first_name = new_first_name

    def get_surname(self) :
        #ToDo4
        return self.__surname

    def set_surname(self, new_surname):
        #ToDo5
        self.__surname = new_surname

    def get_speciality(self) :
        #ToDo6
        return self.__speciality

    def set_speciality(self, new_speciality):
        #ToDo7
        self.__speciality = new_speciality

    def add_patient(self, patient):
       """Add a patient to the doctor"""
       if patient not in self.__patients:
            self.__patients.append(patient)




    def remove_patient(self, patient):
        """Remove a patient from the doctor's list"""
        if patient in self.__patients:
            self.__patients.remove(patient)

    def get_patients(self):
        """Return all patients assigned to the doctor"""
        return self.__patients

    def print_patients(self):
        """Print all assigned patients"""
        if len(self.__patients) == 0:
            print("No patients assigned.")
        else:
            for patient in self.__patients:
                print(patient)

    def add_appointment(self, appointment):
        self.__appointments.append(appointment)

    def view_appointments(self):
        if not self.__appointments:
            print("No appointments.")
        else:
            for index, app in enumerate(self.__appointments, 1):
                print(f"{index}. {app}")


    def __str__(self) :
        return f'{self.full_name():^30}|{self.__speciality:^15}'
