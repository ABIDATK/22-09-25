my_dict = {'a': 2, 'b': 3, 'c': 4,'d':5,'e':6}
result = 1
for value in my_dict.values():
    result=result*value
    print("The product of all dictionary values is:", result)
