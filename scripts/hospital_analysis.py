import pandas as pd

df_visit1 = pd.read_csv("data/Visit_Part1.csv")
df_visit2 = pd.read_csv("data/Visit_Part2.csv")
df_visit3 = pd.read_csv("data/Visit_Part3.csv")
df_patient = pd.read_excel("data/Patient.xlsx")
department = pd.read_csv("data/Department.csv")
all_visits = pd.concat([df_visit1, df_visit2, df_visit3], ignore_index=True)
print(department.columns)
print(df_patient.columns)
print(all_visits.columns)
all_patients = pd.merge(
    df_patient, all_visits, left_on="patientID", right_on="patient_id"
)
print(all_patients.columns)
all_patients = all_patients.drop(columns=["patientID"])
final_patient_report = pd.merge(
    department, all_patients, left_on="Department_Code", right_on="dept_code"
)
final_patient_report = final_patient_report.drop(columns=["dept_code"])
print(final_patient_report.columns)
final_patient_report.to_excel("data/final_patient_report.xlsx")
# Next you need to make the graphs
import matplotlib.pyplot as plt

final_patient_report["sex"].value_counts().plot(kind="bar")
plt.title("Number of visits by genders")
plt.xlabel("Geneder")
plt.ylabel("Number of visits")
plt.show()
final_patient_report["Department_Name"].value_counts().plot(kind="bar")
plt.title("Number of visits per deprartment")
plt.xlabel("Department")
plt.ylabel("Number of visits")
plt.show()
