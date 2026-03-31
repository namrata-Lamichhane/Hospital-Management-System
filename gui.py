import tkinter as tk
from tkinter import messagebox, simpledialog
from Admin import Admin
from Doctor import Doctor
from Patient import Patient


def initialize_system():
    """Create admin, doctors, and patients for the system"""
    admin = Admin('admin', '123', 'B1 1AB')
    doctors = [
        Doctor('John', 'Smith', 'Internal Med.'),
        Doctor('Jone', 'Smith', 'Pediatrics'),
        Doctor('Prakash', 'Bhujel', 'Cardiology'),
        Doctor('Shree', 'Shrestha', 'Neurology'),
        Doctor('Sarita', 'Sapkota', 'Orthopedics'),
    ]
    patients = [
        Patient('Sara', 'Smith', 20, '07012345678', '123 Main St', 'B1 234', illness='Cold', family_id='F1'),
        Patient('Mike', 'Jones', 37, '07555551234', '456 Oak Ave', 'L2 2AB', illness='Flu', family_id='F2'),
        Patient('David', 'Smith', 15, '07123456789', '123 Main St', 'C1 ABC', illness='Cold', family_id='F1'),
        Patient('Namrata', 'Lamichhane', 28, '07987654321', '789 Elm St', 'E2 7GH', illness='Fever', family_id='F3'),
        Patient('Aakriti', 'Negi', 45, '07888881234', '321 Pine Rd', 'M3 4QW', illness='Headache', family_id='F4'),
        Patient('Sabu', 'Shrestha', 32, '07777771234', '654 Maple Dr', 'N1 9AA', illness='Headache', family_id='F4'),
        Patient('Daniel', 'Thakuri', 54, '07666661234', '987 Cedar Ln', 'S4 8PL', illness='Back Pain', family_id='F5')
    ]
    patients[0].link(doctors[0].full_name())
    doctors[0].add_patient(patients[0])
    patients[1].link(doctors[1].full_name())
    doctors[1].add_patient(patients[1])
    return admin, doctors, patients, []


class LoginWindow:
    """Login screen handler"""
    def __init__(self, admin, doctors, patients, discharged_patients):
        self.admin, self.doctors, self.patients, self.discharged_patients = admin, doctors, patients, discharged_patients
        self.window = tk.Tk()
        self.window.title("Hospital Login")
        self.window.geometry("300x180")
        
        tk.Label(self.window, text="Hospital Management System", font=("Arial", 12)).pack()
        tk.Label(self.window, text="").pack()
        tk.Label(self.window, text="Username:").pack()
        self.username_input = tk.Entry(self.window)
        self.username_input.pack()
        tk.Label(self.window, text="Password:").pack()
        self.password_input = tk.Entry(self.window, show="*")
        self.password_input.pack()
        tk.Label(self.window, text="").pack()
        tk.Button(self.window, text="Login", command=self.check_login).pack()
        self.window.mainloop()
    
    def check_login(self):
        if self.username_input.get() == "admin" and self.password_input.get() == "123":
            messagebox.showinfo("Success", "Login successful!")
            self.window.destroy()
            MainMenu(self.admin, self.doctors, self.patients, self.discharged_patients)
        else:
            messagebox.showerror("Error", "Wrong username or password!")


class MainMenu:
    """Main menu with all operations"""
    def __init__(self, admin, doctors, patients, discharged_patients):
        self.admin, self.doctors, self.patients, self.discharged_patients = admin, doctors, patients, discharged_patients
        self.window = tk.Tk()
        self.window.title("Main Menu")
        self.window.geometry("400x500")
        
        tk.Label(self.window, text="Hospital Management System", font=("Arial", 14)).pack()
        tk.Label(self.window, text="Main Menu", font=("Arial", 11)).pack()
        tk.Label(self.window, text="").pack()
        
        buttons = [
            ("Manage Doctors", self.manage_doctors),
            ("View Patients", self.view_patients),
            ("Discharge Patient", self.discharge_patient),
            ("View Discharged Patients", self.view_discharged),
            ("Assign Doctor to Patient", self.assign_doctor),
            ("Relocate Patient to Another Doctor", self.relocate_patient),
            ("View Family Groups", self.view_family_groups),
            ("View Illness Chart", self.view_illness_chart),
            ("View Management Report", self.view_report),
            ("Update Admin Details", self.update_admin),
        ]
        
        for text, cmd in buttons:
            tk.Button(self.window, text=text, width=35, command=cmd).pack()
        
        tk.Label(self.window, text="").pack()
        tk.Button(self.window, text="Exit Program", width=35, command=self.exit_program).pack()
        self.window.mainloop()
    
    def manage_doctors(self):
        DoctorManagementWindow(self.window, self.admin, self.doctors)
    
    def view_patients(self):
        self.show_list("View Patients", "List of Patients", self.patients,
                      "ID |          Full Name           |      Doctor's Full Name      | Age |    Mobile     | Postcode\n" + "-" * 110)
    
    def discharge_patient(self):
        if not self.patients:
            messagebox.showinfo("Info", "No patients to discharge")
            return
        
        win = tk.Toplevel(self.window)
        win.title("Discharge Patient")
        win.geometry("400x200")
        tk.Label(win, text="Discharge Patient", font=("Arial", 12)).pack()
        tk.Label(win, text="").pack()
        tk.Label(win, text=f"Total patients: {len(self.patients)}").pack()
        tk.Label(win, text="Enter Patient ID to discharge:").pack()
        patient_id_input = tk.Entry(win)
        patient_id_input.pack()
        tk.Label(win, text="").pack()
        
        def do_discharge():
            try:
                patient_id = int(patient_id_input.get()) - 1
                if 0 <= patient_id < len(self.patients):
                    discharged = self.patients.pop(patient_id)
                    self.discharged_patients.append(discharged)
                    messagebox.showinfo("Success", f"Patient {discharged.full_name()} discharged successfully!")
                    win.destroy()
                else:
                    messagebox.showerror("Error", "Invalid Patient ID!")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number!")
        
        tk.Button(win, text="Discharge", command=do_discharge).pack()
        tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def view_discharged(self):
        if not self.discharged_patients:
            messagebox.showinfo("Info", "No discharged patients")
            return
        self.show_list("Discharged Patients", "Discharged Patients", self.discharged_patients,
                      "ID |          Full Name           |      Doctor's Full Name      | Age |    Mobile     | Postcode\n" + "-" * 110)
    
    def assign_doctor(self):
        self.assign_or_relocate("Assign Doctor to Patient", "Assign", is_assign=True)
    
    def relocate_patient(self):
        self.assign_or_relocate("Relocate Patient to Another Doctor", "Relocate", is_assign=False)
    
    def assign_or_relocate(self, title, btn_text, is_assign):
        win = tk.Toplevel(self.window)
        win.title(title)
        win.geometry("400x250")
        tk.Label(win, text=title, font=("Arial", 11)).pack()
        tk.Label(win, text="").pack()
        tk.Label(win, text="Enter Patient ID:").pack()
        patient_id_input = tk.Entry(win)
        patient_id_input.pack()
        tk.Label(win, text="").pack()
        tk.Label(win, text=f"Enter {'Doctor' if is_assign else 'New Doctor'} ID:").pack()
        doctor_id_input = tk.Entry(win)
        doctor_id_input.pack()
        tk.Label(win, text="").pack()
        
        def do_action():
            try:
                patient_id = int(patient_id_input.get()) - 1
                doctor_id = int(doctor_id_input.get()) - 1
                
                if not (0 <= patient_id < len(self.patients) and 0 <= doctor_id < len(self.doctors)):
                    messagebox.showerror("Error", "Invalid Patient or Doctor ID!")
                    return
                
                old_doctor = self.patients[patient_id].get_doctor()
                if old_doctor != 'None':
                    for doc in self.doctors:
                        if doc.full_name() == old_doctor:
                            doc.remove_patient(self.patients[patient_id])
                            break
                
                self.patients[patient_id].link(self.doctors[doctor_id].full_name())
                self.doctors[doctor_id].add_patient(self.patients[patient_id])
                messagebox.showinfo("Success", f"{btn_text} successful!")
                win.destroy()
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers!")
        
        tk.Button(win, text=btn_text, command=do_action).pack()
        tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def view_family_groups(self):
        families = {}
        for patient in self.patients:
            fid = patient.get_family_id()
            if fid:
                families.setdefault(fid, []).append(patient)
        
        win = tk.Toplevel(self.window)
        win.title("Family Groups")
        win.geometry("500x400")
        tk.Label(win, text="Family Groups", font=("Arial", 12)).pack()
        text_box = tk.Text(win, width=60, height=20)
        text_box.pack()
        
        if not families:
            text_box.insert(tk.END, "No family groups found.")
        else:
            text_box.insert(tk.END, "=" * 50 + "\n     FAMILY GROUPS\n" + "=" * 50 + "\n\n")
            for fid, members in families.items():
                text_box.insert(tk.END, f"Family ID: {fid}\n")
                for patient in members:
                    text_box.insert(tk.END, f"  - {patient.full_name()}\n")
                text_box.insert(tk.END, "\n")
        
        text_box.config(state=tk.DISABLED)
        tk.Button(win, text="Close", command=win.destroy).pack()
    
    def view_illness_chart(self):
        illness_count = {}
        for patient in self.patients:
            illness = patient.get_illness()
            if illness:
                illness_count[illness] = illness_count.get(illness, 0) + 1
        
        win = tk.Toplevel(self.window)
        win.title("Illness Chart")
        win.geometry("600x400")
        tk.Label(win, text="Illness Distribution Chart", font=("Arial", 12)).pack()
        text_box = tk.Text(win, width=70, height=20)
        text_box.pack()
        
        if not illness_count:
            text_box.insert(tk.END, "No illness data available.")
        else:
            text_box.insert(tk.END, "=" * 60 + "\n     ILLNESS DISTRIBUTION CHART\n" + "=" * 60 + "\n\n")
            for illness, count in sorted(illness_count.items()):
                bar = '█' * count
                percentage = (count / len(self.patients)) * 100
                text_box.insert(tk.END, f"{illness:20} | {bar} ({count} patients, {percentage:.1f}%)\n")
        
        text_box.config(state=tk.DISABLED)
        tk.Button(win, text="Close", command=win.destroy).pack()
    
    def view_report(self):
        win = tk.Toplevel(self.window)
        win.title("Management Report")
        win.geometry("700x500")
        tk.Label(win, text="Management Report", font=("Arial", 12)).pack()
        text_box = tk.Text(win, width=85, height=25)
        text_box.pack()
        
        text_box.insert(tk.END, "=" * 60 + "\n          MANAGEMENT REPORT\n" + "=" * 60 + "\n\n")
        text_box.insert(tk.END, f"Total doctors in system: {len(self.doctors)}\n")
        text_box.insert(tk.END, f"Total active patients: {len(self.patients)}\n\n")
        text_box.insert(tk.END, "--- Patients per Doctor ---\n")
        
        for doctor in self.doctors:
            text_box.insert(tk.END, f"{doctor.full_name():30} : {len(doctor.get_patients())} patients\n")
        
        illness_count = {}
        for patient in self.patients:
            illness = patient.get_illness()
            if illness:
                illness_count[illness] = illness_count.get(illness, 0) + 1
        
        text_box.insert(tk.END, "\n--- Patients by Illness Type ---\n")
        if illness_count:
            for illness, count in illness_count.items():
                text_box.insert(tk.END, f"{illness:20} : {count} patients\n")
        else:
            text_box.insert(tk.END, "No illness data recorded\n")
        
        text_box.config(state=tk.DISABLED)
        tk.Button(win, text="Close", command=win.destroy).pack()
    
    def update_admin(self):
        win = tk.Toplevel(self.window)
        win.title("Update Admin Details")
        win.geometry("350x250")
        tk.Label(win, text="Update Admin Details", font=("Arial", 12)).pack()
        tk.Label(win, text="").pack()
        tk.Label(win, text="Choose what to update:").pack()
        tk.Label(win, text="1 - Username\n2 - Password\n3 - Address").pack()
        tk.Label(win, text="").pack()
        tk.Label(win, text="Enter option (1, 2, or 3):").pack()
        option_input = tk.Entry(win)
        option_input.pack()
        tk.Label(win, text="").pack()
        
        def do_update():
            option = option_input.get()
            if option == '1':
                new = simpledialog.askstring("Update", "Enter new username:")
                if new:
                    self.admin._Admin__username = new
                    messagebox.showinfo("Success", "Username updated!")
                    win.destroy()
            elif option == '2':
                new = simpledialog.askstring("Update", "Enter new password:")
                if new and new == simpledialog.askstring("Update", "Confirm new password:"):
                    self.admin._Admin__password = new
                    messagebox.showinfo("Success", "Password updated!")
                    win.destroy()
                elif new:
                    messagebox.showerror("Error", "Passwords do not match!")
            elif option == '3':
                new = simpledialog.askstring("Update", "Enter new address:")
                if new:
                    self.admin._Admin__address = new
                    messagebox.showinfo("Success", "Address updated!")
                    win.destroy()
            else:
                messagebox.showerror("Error", "Invalid option! Choose 1, 2, or 3.")
        
        tk.Button(win, text="Update", command=do_update).pack()
        tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def show_list(self, title, label, items, header):
        win = tk.Toplevel(self.window)
        win.title(title)
        win.geometry("700x400")
        tk.Label(win, text=label, font=("Arial", 12)).pack()
        text_box = tk.Text(win, width=85, height=20)
        text_box.pack()
        text_box.insert(tk.END, header + "\n")
        for index, item in enumerate(items):
            text_box.insert(tk.END, f"{index+1:3}|{item}\n")
        text_box.config(state=tk.DISABLED)
        tk.Button(win, text="Close", command=win.destroy).pack()
    
    def exit_program(self):
        if messagebox.askquestion("Exit", "Are you sure you want to exit?") == 'yes':
            self.window.destroy()


class DoctorManagementWindow:
    """Window to manage doctors"""
    def __init__(self, parent, admin, doctors):
        self.parent, self.admin, self.doctors = parent, admin, doctors
        self.window = tk.Toplevel(parent)
        self.window.title("Doctor Management")
        self.window.geometry("400x300")
        
        tk.Label(self.window, text="Doctor Management", font=("Arial", 12)).pack()
        tk.Label(self.window, text="").pack()
        
        for text, cmd in [("Register New Doctor", self.register_doctor),
                          ("View All Doctors", self.view_doctors),
                          ("Update Doctor", self.update_doctor),
                          ("Delete Doctor", self.delete_doctor)]:
            tk.Button(self.window, text=text, width=30, command=cmd).pack()
        
        tk.Label(self.window, text="").pack()
        tk.Button(self.window, text="Close", width=30, command=self.window.destroy).pack()
    
    def register_doctor(self):
        first_name = simpledialog.askstring("Register", "Enter doctor's first name:")
        if not first_name:
            return
        surname = simpledialog.askstring("Register", "Enter doctor's surname:")
        if not surname:
            return
        speciality = simpledialog.askstring("Register", "Enter doctor's speciality:")
        if not speciality:
            return
        
        for doctor in self.doctors:
            if doctor.get_first_name().lower() == first_name.lower() and doctor.get_surname().lower() == surname.lower():
                messagebox.showerror("Error", "Doctor already exists!")
                return
        
        self.doctors.append(Doctor(first_name, surname, speciality))
        messagebox.showinfo("Success", "Doctor registered successfully!")
    
    def view_doctors(self):
        win = tk.Toplevel(self.window)
        win.title("View Doctors")
        win.geometry("600x400")
        tk.Label(win, text="List of Doctors", font=("Arial", 12)).pack()
        text_box = tk.Text(win, width=70, height=20)
        text_box.pack()
        text_box.insert(tk.END, "ID |          Full Name           |  Speciality\n" + "-" * 60 + "\n")
        for index, doctor in enumerate(self.doctors):
            text_box.insert(tk.END, f"{index+1:3}|{doctor}\n")
        text_box.config(state=tk.DISABLED)
        tk.Button(win, text="Close", command=win.destroy).pack()
    
    def update_doctor(self):
        if not self.doctors:
            messagebox.showinfo("Info", "No doctors to update")
            return
        
        doctor_id = simpledialog.askinteger("Update", f"Enter Doctor ID (1-{len(self.doctors)}):")
        if not doctor_id or not (0 < doctor_id <= len(self.doctors)):
            messagebox.showerror("Error", "Invalid Doctor ID!")
            return
        
        doctor_id -= 1
        choice = simpledialog.askstring("Update", "Update:\n1 - First Name\n2 - Surname\n3 - Speciality\nEnter choice:")
        
        if choice == '1':
            new = simpledialog.askstring("Update", "Enter new first name:")
            if new:
                self.doctors[doctor_id].set_first_name(new)
                messagebox.showinfo("Success", "First name updated!")
        elif choice == '2':
            new = simpledialog.askstring("Update", "Enter new surname:")
            if new:
                self.doctors[doctor_id].set_surname(new)
                messagebox.showinfo("Success", "Surname updated!")
        elif choice == '3':
            new = simpledialog.askstring("Update", "Enter new speciality:")
            if new:
                self.doctors[doctor_id].set_speciality(new)
                messagebox.showinfo("Success", "Speciality updated!")
        else:
            messagebox.showerror("Error", "Invalid choice!")
    
    def delete_doctor(self):
        if not self.doctors:
            messagebox.showinfo("Info", "No doctors to delete")
            return
        
        doctor_id = simpledialog.askinteger("Delete", f"Enter Doctor ID to delete (1-{len(self.doctors)}):")
        if not doctor_id or not (0 < doctor_id <= len(self.doctors)):
            messagebox.showerror("Error", "Invalid Doctor ID!")
            return
        
        doctor_id -= 1
        if messagebox.askquestion("Confirm", f"Delete Dr. {self.doctors[doctor_id].full_name()}?") == 'yes':
            self.doctors.pop(doctor_id)
            messagebox.showinfo("Success", "Doctor deleted successfully!")


if __name__ == "__main__":
    admin, doctors, patients, discharged_patients = initialize_system()
    LoginWindow(admin, doctors, patients, discharged_patients)