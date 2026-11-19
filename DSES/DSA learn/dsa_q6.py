def is_palindrome(s) :
  s = s.lower()
  if s == s[::-1] :
    return True
  else :
    return False

s = input("Enter a word: ")
call = is_palindrome(s)
print("Is Palindrome: " , call)