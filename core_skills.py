import random
rand_list = [random.randint(1,20) for i in range(10)]

# list_comprehension_below_10 =

list_comprehension_below_10 = [num for num in rand_list if num < 10]

# Using Filter  =
filter_function_below_10 = list(filter(lambda x: x < 10, rand_list))


print("original list: ", rand_list)
print("List Comprehension result: ", list_comprehension_below_10)
print("Filter Function result: ", filter_function_below_10)