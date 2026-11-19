def check_evenodd(num) :
  if num%2 == 0 :
    return "Even"
  else :
    return "Odd"
num = int(input("Enter a number: "))
call = check_evenodd(num)
print("The given number is: " , call)