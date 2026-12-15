#JSON File Reader: Load JSON data & print formatted output

import json

with open("student.json","r") as f:
    content = json.load(f)

print("--------student details----------")

for key,value in content.items():
    if isinstance(value,list):
        print(key,":",", ".join(value))
    else:
        print(key,":",value)
        
'''for key in content:
    print(key,":",content[key])'''


'''print(f"Name        : {content['name']}")
print(f"Age         : {content['age']}")
print(f"Department  : {content['department']}")
print(f"College     : {content['college']}")
print(f"Year        : {content['year']}")
print("Skills      :",", ".join(content["skills"]))
print(f"CGPA        : {content['cgpa']}")'''