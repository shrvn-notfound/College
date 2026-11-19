arr = [1, 2, 2, 3, 3, 3, 4, 4, 5]

frequency = {}

for num in arr :
  if num in frequency:
    frequency[num] += 1
  else:
    frequency[num] = 1
for num, count in frequency.items():
    print(num, "occurs", count, "times")
