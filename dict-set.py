square_list = [x**2 for x in range(1, 11)]
square_set = {x**2 for x in range(1, 11)}
square_dict = {x: x**2 for x in range(1, 11)}
print("List of Squares:")
print(square_list)
print("\nSet of Unique Squares:")
print(square_set)
print("\nDictionary of Numbers and Their Squares:")
print(square_dict)
