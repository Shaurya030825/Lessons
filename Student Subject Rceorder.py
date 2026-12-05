student_data= {
    "id1": {"name": "Sara", "class": "V", "subject": "english, math , science"},
    "id2":{"name": "David", "class": "V", "subject": "english, math, science"},
    "id3":{"name": "Sara", "class": "V", "subject": "english, maths, science"},
    "id4": {"name": "Surya", "class": "V", "subject": "english, maths, coding"}
    }

print("Original students record")
print(student_data)

print("")
print("Details of id1 are:")
print(student_data.get("id1", "Not Found"))

print("")
print("Details of id5 are:")
print(student_data.get("id5", "Not Found"))

student_data["id5"]= {
    "name": "Anaya",
    "class": "V",
    "subject": "english, art , science"
    }

print("")
print("After adding id5:")
print(student_data)

student_data["id2"]["subject"]= "maths, english, coding"
print("After updating id 2 subjects")
print(student_data["id2"])

cleaned_data= {}
seened_data= []

for student_id, details in student_data.items():
    unique_key= (details["name"], details["class"], details["subject"])

    if unique_key not in seened_data:
        seened_data.append(unique_key)
        cleaned_data[student_id]= details

student_data= cleaned_data

print("")
print("After removing duplicate records:")

removed_student= student_data.pop("id4", "student not found:")

print("Removed students:", removed_student)

print("Total student records left :", len(student_data))

print("===FINAL STUEDNT SUBJECT RECORDS===")

for student_id,details in student_data.items():
    print(student_id,":", details)

print("========================================================================")