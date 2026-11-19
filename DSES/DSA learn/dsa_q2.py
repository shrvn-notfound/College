def largest(a,b) :
  if a > b :
    return a 
  elif a < b: 
    return b
  else :
    return a

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

call = largest(a,b)

print("The larger number is: " , call)