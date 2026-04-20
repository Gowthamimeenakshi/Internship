my_dict={
    "Name":"Meenakshi",
    "Age":20,
    "Course":"BCA"      
    }
print(my_dict)

x=my_dict.keys()
y=my_dict.values()

print(x)
print(y)

my_dict.update({"Age":19})
my_dict.update({"Place":"Thiruvalla"})
print(my_dict)

for x in my_dict.keys():
    print(x)


