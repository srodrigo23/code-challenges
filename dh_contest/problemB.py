A, B, N = [int(x) for x in input().split()]

def fibModificado(p, u, cant):
  f = 0
  for _ in range(cant-2):
    f = p + (u*u)
    p = u
    u = f
  return f
  
# if cont == N-2:
  #   return u*u + p
  # else:
  #   return fibModificado(u, (u*u)+p, cont+1)

print(fibModificado(A, B, N), end='')