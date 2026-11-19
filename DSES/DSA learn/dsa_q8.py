def is_prime(n) :
  if n <= 1 :
    return False 
  for i in range(2,n) :
    if n%i == 0 :
      return False 

  return True
n = int(input("Enter a number: "))
call = is_prime(n)

print("is prime: ", call)