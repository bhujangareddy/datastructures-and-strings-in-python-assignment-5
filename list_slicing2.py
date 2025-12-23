# Demonstrate List Slicing

num_list = [1,2,3,4,5,6,7,8,9,10]

print(f"Original List: {num_list}")

first_five_ele = num_list[0:5]
print(f"Extracted first five elements: {first_five_ele}")

# rev_list = first_five_ele[5::-1]
first_five_ele.reverse()
print(f"Reversed extracted elements: {first_five_ele}") 