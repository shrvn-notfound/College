arr = [12, 45, 7, 89, 23, 56]


def second_largest(arr) :
  largest = float('-inf')
  second = float('-inf')

  for num in arr :
    if num > largest :
      second = largest
      largest = num
    elif num > second and num < largest :
      second = num 
  return second

print(second_largest(arr))