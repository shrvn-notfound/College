def isarmstrong(n):
  original = n
  temp = n 
  count = 0
  while temp > 0 :
    temp = temp//10
    count += 1
  total = 0
  while n > 0 :
    digit = n%10
    n = n//10
    total += digit**count

  if total == original :
    return True 
  else :
    return False

n = int(input("Enter a number: "))
print("Is armstrong number: " , isarmstrong(n))