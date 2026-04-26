my_list = [10, 20, 30, 40, 50]
print("Original List:", my_list)

# Access elements
print("First element:", my_list[0])
print("Last element:", my_list[-1])

# 1.2 Add and Remove list elements
# Adding elements
my_list.append(60)              # Add at end
my_list.insert(2, 25)          # Add at specific position
print("After Adding Elements:", my_list)

# Removing elements
my_list.remove(30)             # Remove specific value
popped_element = my_list.pop() # Remove last element
print("After Removing Elements:", my_list)
print("Popped Element:", popped_element)

# 1.3 Sort list elements
my_list.sort()
print("Sorted List:", my_list)

# 1.4 Reverse list elements
my_list.reverse()
print("Reversed List:", my_list)

# ----ouyput----
# Original List: [10, 20, 30, 40, 50]
# First element: 10
# Last element: 50
# After Adding Elements: [10, 20, 25, 30, 40, 50, 60]
# After Removing Elements: [10, 20, 25, 40, 50]
# Popped Element: 60
# Sorted List: [10, 20, 25, 40, 50]
# Reversed List: [50, 40, 25, 20, 10]Original List: [10, 20, 30, 40, 50]
# First element: 10
# Last element: 50
# After Adding Elements: [10, 20, 25, 30, 40, 50, 60]
# After Removing Elements: [10, 20, 25, 40, 50]
# Popped Element: 60
# Sorted List: [10, 20, 25, 40, 50]
# Reversed List: [50, 40, 25, 20, 10]