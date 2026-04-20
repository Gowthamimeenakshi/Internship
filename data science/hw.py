#list_1 Question

my_list=[10,20,30,40,50]
print("Normal List:",my_list)


my_list.append(60)
print("Append:",my_list)


my_list.insert(1,15)
print("Insert:",my_list)


my_list.remove(60)
print("Remove:",my_list)



my_list.pop()
print("Pop:",my_list)



print("Length of list:",len(my_list))

print(  )

#2 Question

my_list=(1,2,3,4,5,6,7,8,9,10)
print("Even numbers:")
for num in my_list:
    if num%2==0:
        print(num)

print(  )


#Tuple_3 Question

my_tup=(1,2,3,4,5,6,7,8,9,10)
print("Normal Tup:",my_tup)


temp_list=list(my_tup)

temp_list[2]=22

my_tup=tuple(temp_list)

print("Modified Tup:",my_tup)

print(  )

#fn_4 Question

def square(num):
    print(num*num)
square(5)

print(  )

#5 Question

def student_details(name,age,course):
    print("Name:",name)
    print("Age:",age)
    print("Course:",course)
student_details(name='Meenakshi',age=20,course='BCA')



