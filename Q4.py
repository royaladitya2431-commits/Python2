# 4.1 Create and access dictionary elements
dict1 = {"name": "Adii", "age": 20, "course": "Python"}
print("Original Dictionary:", dict1)

# Access elements
print("Name:", dict1["name"])
print("Age:", dict1.get("age"))

# 4.2 Update Dictionary
dict1["age"] = 21                 # Update existing value
dict1["city"] = "Pune"            # Add new key-value pair
print("After Update:", dict1)

# 4.3 Removing Elements
dict1.pop("course")               # Remove specific key
del dict1["city"]                 # Delete key
print("After Removing Elements:", dict1)

# 4.4 Merging dictionaries
dict2 = {"grade": "A", "marks": 85}

# Method 1: using update()
merged_dict = dict1.copy()
merged_dict.update(dict2)

print("Merged Dictionary:", merged_dict)

# --------output------
# Original Dictionary: {'name': 'Adii', 'age': 20, 'course': 'Python'}
# Name: Adii
# Age: 20
# After Update: {'name': 'Adii', 'age': 21, 'course': 'Python', 'city': 'Pune'}
# After Removing Elements: {'name': 'Adii', 'age': 21}
# Merged Dictionary: {'name': 'Adii', 'age': 21, 'grade': 'A', 'marks': 85}