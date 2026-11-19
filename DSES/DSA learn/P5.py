print("Data Structures And Their Operations")


# Lists

print("\n\nLists\n")

fruits_list = ["Apple", "Banana", "Cherry", "Mango"]
print("Create List : ", fruits_list)

# Access operation
print("\nAccess element at index 2 : ", fruits_list[2])

# Update operation
fruits_list[1] = "Orange"
print("\nUpdate Banana to Orange : ", fruits_list)

# Add operation
fruits_list.append("Guava")
print("\nAdd Guava : ", fruits_list)

# Delete operation
del fruits_list[3]
print("\nDelete element at index 3 : ", fruits_list)


# Tuples

print("\n\nTuples\n")

fruits_tuple = ("Apple", "Banana", "Cherry", "Mango")
print("Create Tuple : ", fruits_tuple)

# Access operation
print("\nAccess element at index 2 : ", fruits_tuple[2])

# Update operation (Create a new tuple)
fruits_tuple = fruits_tuple[:1] + ("Orange",) + fruits_tuple[2:]
print("\nUpdate Banana to Orange : ", fruits_tuple)

# Add operation
fruits_tuple = fruits_tuple + ("Guava",)
print("\nAdd Guava : ", fruits_tuple)

# Delete operation (Create a new tuple)
fruits_tuple = fruits_tuple[:3] + fruits_tuple[4:]
print("\nDelete element at index 3 : ", fruits_tuple)


# Sets

print("\n\nSets\n")

fruits_set = {"Apple", "Banana", "Cherry", "Mango"}
print("Create Set : ", sorted(fruits_set))

# Access operation
print("\nCheck Cherry in Set : ", "Cherry" in fruits_set)

# Update operation
fruits_set.discard("Banana")
fruits_set.add("Orange")
print("\nUpdate Banana to Orange : ", sorted(fruits_set))

# Add operation
fruits_set.add("Guava")
print("\nAdd Guava : ", sorted(fruits_set))

# Delete operation
fruits_set.discard("Mango")
print("\nDelete Mango : ", sorted(fruits_set))


# Dictionaries

print("\n\nDictionaries\n")

fruits_dict = {
    "first": "Apple",
    "second": "Banana",
    "third": "Cherry",
    "fourth": "Mango"
}
print("Create Dictionary : ", fruits_dict)

# Access operation
print("\nAccess value of third : ", fruits_dict["third"])

# Update operation
fruits_dict["second"] = "Orange"
print("\nUpdate Banana to Orange : ", fruits_dict)

# Add operation
fruits_dict["fifth"] = "Guava"
print("\nAdd Guava : ", fruits_dict)

# Delete operation
del fruits_dict["fourth"]
print("\nDelete fourth element : ", fruits_dict)