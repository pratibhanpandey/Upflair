#dictonary
#mutable, unordered, key value pair 
student={
    "name":"pratibha",
    "class": "4th year",
    "branch": "Ai",
    "Roll no": "23AI023",
    "address": "Kanpur",
}
print(student)
print("type of data is:",type(student))
print("length of dictonary:",len(student))

print(student["name"])
print(student["class"])

print(student.get('name'))
print(student.keys())
print(student.values())

student['cgpa']=10
print(student)

student['name']="oshi"
print(student)

#take input to my value
dict1={"name": input("enter your name"),
      "age": input("enter your age")
}
print(dict1)

a=input("add the address")
dict2= {"address": a}
print(dict2)

#to change name of the key

