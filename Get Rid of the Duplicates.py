student_data= {
    "1d1":{"Name": "Sara", "Class": "V", "subject_integration": "english, science and maths"},
    "id2": {"Name": "David", "Class": "V", "subject_integration": "english, science and maths"},
    "id3": {"Name": "Sara", "Class": "V", "subject_integration": "english, science and maths"},
    "id4": {"Name": "Surya", "Class": "V", "subject_integration": "englis, science and maths"},
}

result= {}
seen_keys= []
for student_id, details in student_data.items():
    unique_key=(details["Name"], details["Class"], details["subject_integration"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id]= details

for k, v in result.items():
    print(k,":",v)