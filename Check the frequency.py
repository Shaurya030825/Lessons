test_dict= {"Codingal": 2, "Is": 2, "Best": 2, "For": 2, "Coding": 1}
print("The original dictionary is:" + str(test_dict))
k=2
result=0
for key in test_dict:
    if test_dict[key]== k:
        result+=1
print("The frequency of K is:", result) 