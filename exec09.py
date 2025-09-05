from collections import Counter

produtos_a = ["banana", "maçã"]

produtos_b = ["laranja", "pera"]

produtos_c = ["laranja", "banana", "maçã", "romã"]

estoque_total = produtos_a + produtos_b + produtos_c
print(estoque_total)

list = Counter(estoque_total)
print(list)
count = 0
for p in list:
    count += 1
print("A lista possui", count, "elementos")