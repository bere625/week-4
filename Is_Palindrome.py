import re
def isPalindrome(s):
    s = s.lower()
    pattern = r'[^A-Za-z0-9]'
    s = re.sub(pattern, '', s)
  
    return s == s[::-1]
print(isPalindrome("lam Al"))