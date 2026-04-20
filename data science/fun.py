def add(a,b):
     c = a+b
     print("sum",c)
add(a=6,b=10)   



print(       )



def display_info(first_name,last_name):
    print('First Name:',first_name)
    print('Last Name:',last_name)
display_info(first_name='meenakshi',last_name='gireesh')



print(           )



def add(a=7,b=8):
    sum=a+b
    print('sum:',sum)
add(a=2,b=3)
add(a=4)
add()    


print(   )



def sum(*numbers):
    result=0
    for n in numbers:
        result=result+n
    print("sum:",result)
sum(3,56,46,6)
sum(8,0)
sum(22,47,78)        

