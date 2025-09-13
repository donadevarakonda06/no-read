numbers= [1,2,3,4,5]
squared_numbers = list (map(lambda x: x**2,numbers))
print ("squared numbers using map and lambda:",squared_numbers)
def apply_function(func,data_list):
    return [func(y) for x in data_list]
def cube (n):
    return N**3
cubed_numbers = apply_function(cube,numbers)
print ("cubed numbers using custom apply_function:",cubed_numbers)