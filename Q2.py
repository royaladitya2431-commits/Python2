# 2.1 Create and access set elements
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

print("Set 1:", set1)
print("Set 2:", set2)

# Access elements (using loop since sets are unordered)
print("Elements of Set 1:")
for element in set1:
    print(element)

# 2.2 Union of the elements
union_set = set1.union(set2)
print("Union of Set1 and Set2:", union_set)

# 2.3 Intersection of the elements
intersection_set = set1.intersection(set2)
print("Intersection of Set1 and Set2:", intersection_set)

# 2.4 Difference of the elements
difference_set = set1.difference(set2)
print("Difference (Set1 - Set2):", difference_set)

# ----output----
# Set 1: {40, 10, 20, 30}
# Set 2: {40, 50, 60, 30}
# Elements of Set 1:
# 40
# 10
# 20
# 30
# Union of Set1 and Set2: {40, 10, 50, 20, 60, 30}
# Intersection of Set1 and Set2: {40, 30}
# Difference (Set1 - Set2): {10, 20}