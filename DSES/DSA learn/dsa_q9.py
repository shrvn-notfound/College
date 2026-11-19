def sum_of_digits(num) :
  total = 0
  while num > 0 :
    digit = num%10
    num = num // 10
    total += digit
  return total

num = int(input("Enter a number: "))
call = sum_of_digits(num)
print("Sum of digits is: ", call)