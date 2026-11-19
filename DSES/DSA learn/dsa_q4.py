def factorial(n) :
  result = 1
  for i in range(1,n+1):
    result *= i
  return result
n = int(input("Enter a number: "))
call = factorial(n)
print("The factorial of given number is: " , call)