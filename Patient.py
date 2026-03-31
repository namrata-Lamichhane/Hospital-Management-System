class Patient:
    """Patient class"""

    id_counter = 1

    def __init__(self,first_name,surname,age,mobile,address,postcode='',illness='',symptoms=None,doctor='None',family_id=None):
        self.__id = Patient.id_counter
        Patient.id_counter += 1

        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            address (string): Home address
            postcode (string): Postcode
            illness (string): Illness type
            symptoms (list): List of symptoms
            doctor (string): Assigned doctor name
            family_id (string): Family group ID
        """

        #ToDo1
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__address = address
        self.__postcode = postcode
        self.__illness = illness
        self.__symptoms = symptoms if symptoms is not None else []
        self.__doctor = doctor
        self.__family_id = family_id

    def full_name(self):
        """full name is first_name and surname"""
        #ToDo2
        return f"{self.__first_name} {self.__surname}"

    def get_doctor(self):
        #ToDo3
        return self.__doctor

    def get_illness(self):
        return self.__illness

    def get_age(self):
        return self.__age

    def get_mobile(self):
        return self.__mobile

    def get_address(self):
        return self.__address

    def get_id(self):
        return self.__id

    def get_family_id(self):
        return self.__family_id

    def link(self, doctor):
        """Args: doctor(string): the doctor full name"""
        self.__doctor = doctor

    def add_symptom(self, symptom):
        """Add a symptom to the patient"""
        self.__symptoms.append(symptom)

    def print_symptoms(self):
        """prints all the symptoms"""
        #ToDo4
        if not self.__symptoms:
            print("No symptoms recorded")
        else:
            for symptom in self.__symptoms:
                print(f"- {symptom}")

    def appointments_per_month(self):
        """Returns number of appointments per month"""
        return {}

    def to_file_string(self):
        """Convert patient data to file format"""
        symptoms_str = "|".join(self.__symptoms)
        return (
            f"{self.__first_name},{self.__surname},{self.__age},{self.__mobile},"
            f"{self.__address},{self.__postcode},{self.__illness},"
            f"{symptoms_str},{self.__doctor},{self.__family_id}\n"
        )

    @staticmethod
    def from_file_string(line):
        """Create a Patient object from a file line"""
        try:
            data = line.strip().split(",")
            symptoms = data[7].split("|") if len(data) > 7 and data[7] else []

            return Patient(
                first_name=data[0],
                surname=data[1],
                age=int(data[2]),
                mobile=data[3],
                address=data[4],
                postcode=data[5] if len(data) > 5 else '',
                illness=data[6] if len(data) > 6 else '',
                symptoms=symptoms,
                doctor=data[8] if len(data) > 8 else 'None',
                family_id=data[9] if len(data) > 9 else None
            )
        except (IndexError, ValueError) as e:
            print(f"Error loading patient from file: {e}")
            return None

    def __str__(self):
        return (
            f'{self.full_name():^30}|'
            f'{self.__doctor:^30}|'
            f'{self.__age:^5}|'
            f'{self.__mobile:^15}|'
            f'{self.__postcode:^10}'
        )
