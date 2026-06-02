
#s = "([)]"
s = "([)]"
def check_string(s:str)->str:
  ans = 'valid'
  valid = ['()', '{}', "[]"]

  while s:
    len_s_ini = len(s)
    for p in valid:
      s = s.replace(p, '')
    if len_s_ini == len(s):
      ans = 'invalid'
      return ans
  return ans

print(check_string(s))
