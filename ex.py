# [ WHAT_TO_KEEP   for ITEM in COLLECTION   if CONDITION ]
# nums = [1, 2, 3, 4, 5, 6]
# evens_sq = [n * n for n in nums if n % 2 == 0]
# print(evens_sq)

# --- Dict Comprehension ---
# square_map = {n: n * n for n in range(1,7) if n % 2 == 0}
# print(square_map) # {2: 4, 4: 16, 6: 36}

# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w for w in words}
# print(unique_lower) # {'python', 'sql', 'genai'}

# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w for w in words}
# print(unique_lower)


# compreshension
# for i in range(1,10):
#      for j in range(1,10):
#         print(f"{i}*{j}={i*j}") 

# compreshension
# a=[f"{i}*{j}={i*j}" for i in range(1,10) for j in range(1,10)]
# print(a)

# matrix = [[1, 2, 3], [4, 5, 6]]
# flat = []
# for row in matrix:          # 1. Outer loop
#     for num in row:         # 2. Inner loop
#         flat.append(num)    # 3. Result
# print(flat)  # [1, 2, 3, 4, 5, 6]

# comprehenssion
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [num for row in matrix for num in row]
print(flat)
