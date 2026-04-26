# 3.1 Create and access tuple elements
t1 = (10, 20, 30, 40)
print("Tuple t1:", t1)

# Access elements
print("First element:", t1[0])
print("Last element:", t1[-1])

# 3.2 Nested Tuple
t2 = (t1, (50, 60, 70))
print("Nested Tuple:", t2)

# Access nested elements
print("Access element from nested tuple:", t2[1][0])  # 50

# 3.3 Repetition of tuple
t3 = t1 * 2
print("Repeated Tuple:", t3)

# 3.4 Concatenation of tuples
t4 = t1 + (50, 60)
print("Concatenated Tuple:", t4)

# ------ouyput----
# Tuple t1: (10, 20, 30, 40)
# First element: 10
# Last element: 40
# Nested Tuple: ((10, 20, 30, 40), (50, 60, 70))
# Access element from nested tuple: 50
# Repeated Tuple: (10, 20, 30, 40, 10, 20, 30, 40)
# Concatenated Tuple: (10, 20, 30, 40, 50, 60)