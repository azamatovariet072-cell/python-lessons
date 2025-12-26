# 1
x = [7, 3, 12, 5]
converted_x = map(lambda a: a * 2, x)

print( list(converted_x) )

# 2    
fishes = [3, 8, 5, 12, 7, 6]
converted_z = filter(lambda a: True if a % 2 == 0 else False, fishes)

print( list(converted_z) )

# 3
spells = [14, 22, 8, 19, 31, 5]

print(max(spells))

# 4
x = ["hi", "cat", "sun"]
converted_x = map(lambda a: a * 3, x)

print( list(converted_x) )

# 5
numbers = [4, 7, 1, 9, 3]

print(sum(numbers))

# 6
z = [2, 4, 5, 1, 8, 9, 11, 3, 47]

odd_numbers = list(filter(lambda a: a % 2 != 0, z))

print(max(odd_numbers))

# 6
z = [2, 4, 5, 1, 8, 9, 11, 3]
converted_z = filter(lambda a: True if a % 2 != 0 else False, z)

print( max(converted_z) )