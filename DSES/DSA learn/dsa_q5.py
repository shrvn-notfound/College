s = "sbb"

def counting(s) :
  vowels = "aeiou"
  count = 0
  s = s.lower()
  for char in s :
    if char in vowels :
      count += 1
  return count
s = input("Enter the phase: ")
call = counting(s)
print("There are" , call , "Vowels in given phase")