#print("Hello python")
#age="21"
#print(age)
#a=10
#b=20

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> string

name = "pratibha"
print("This is first string: " ,name)
print("Type of string : " ,type(name))
print("len of my string :", len(name))

print("Indexing")

print(name[0])
print(name[1])
print(name[2])
print(name[3])

print("Slicing")
print(name[0:1])
print(name[1:])
print(name[:3])
print(name[:])

upper_case= name.upper() #converts to uppercase
print(upper_case)
lower_case= name.lower() #converts to lowercase
print(lower_case)
name1="PRAtibha"
case_fold= name1.casefold() #converts to lowercase and remove any special characters
print(case_fold)
print(name.capitalize()) #capitalizes the first letter of string
print(name.title()) #capitalizes the first letter of each word in the string

name= "pratibha"
print(name.index("p"))
print(name.count("r"))
print(name.find("t"))
print(name.replace("p" , "a"))

greet="hi anand"
print(greet.replace("hi","hello"))

rollno="     018    "
print(rollno.isdigit())
print(name1.isalpha())
print(name.split)
print(name.split("p"))
print(rollno.strip())
print(rollno.lstrip())
print(rollno.rstrip())

#intro='''Hi, I'm [name]. I'm a motivated and curious person who enjoys learning new things and taking on challenges. I value hard work, creativity, and continuous growth. I enjoy connecting with people, sharing ideas, and working toward meaningful goals. Whether in academics, work, or personal projects, I always try to give my best and make a positive impact. I'm excited to keep learning, growing, and exploring new opportunities.'''

print(f'''Hi, I'm {name}. I'm a motivated and curious person who enjoys learning new things and taking on challenges. I value hard work, creativity, and continuous growth. I enjoy connecting with people, sharing ideas, and working toward meaningful goals. Whether in academics, work, or personal projects, I always try to give my best and make a positive impact. I'm excited to keep learning, growing, and exploring new opportunities.''')

path=r"C:\Users\risha\Desktop\upflyer"
print(path)
import os
print(os.listdir(path))

college_name="anand international college "
college_address="kanota"
print(college_name*3)
print(college_name + college_address)


#list
#mutable ordered , allow duplicate , indexed , hetrogeneous
#there are nested list also
my_list= [1, 2, 3, 4, "hello"]
print(my_list)
print(type(my_list))
print(len(my_list))
print(my_list[0])
print(my_list[3])

#print( my_list.append(100))
lst= my_list.append(100)
print(my_list)
print(lst)

my_list.extend([2,3,6,8])
print(my_list)

lst1=["pra", 3,6,12]
print(lst1 + my_list)

my_list.pop()
print(my_list)

my_list.pop(2)
print(my_list)


lst = [1,2,3,4,5,6]
lst2= [1,2,2,5,2,4]
print(lst+lst2)
# print(lst*lst2)
# print(lst-lst2)
# print(lst/lst2)
print(lst2*3)

#TUPLE : COLLECTION OF IMMUTABLE ITEM , IT ALLOW DUPLICATE VALUE , ORDERED MAINTAIN THE ORDER OF ELEMENT , HETROGENEOUS
tpl= (1,2,3,4,5, "hello" , 2.5 )
print(tpl)
print("tuple of data", type(tpl))
print("length of tuple" , len(tpl))
print("INDEXING\n" , tpl[0])
print(tpl[1])
print(tpl[-1])
print(tpl[4])

print("SLICING\n" , tpl)
print(tpl[:-1])
print(tpl[::2])
print(tpl[::-1])

print(tpl.count(3))
print(tpl.index("hello"))

#tuple unpacing
a, b, c=(1,2,3)
print(a)
print(b)
print(c)

y=1,5,6,7,8,9,2
print(type(y))

print("TYPECASTING:")
print(type(y))
lst8= list(y)
lst8.append(8)

print("list after element was added:", lst8)

print("typecasting back to tuple")
y=tuple(lst)
print(type(y))
print("tuple after element was added:",y)

#dictonary 


