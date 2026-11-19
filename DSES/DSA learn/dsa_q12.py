def isperfect(n) :
  if n<=1 :
    return False
  total = 0
  original = n
  for i in range(1,n) :
     if n%i == 0 :
       total += i
  if total == original :
    return True
  else :
    return False

n = int(input("Enter a number: "))
print("Is perfect number: " , isperfect(n))