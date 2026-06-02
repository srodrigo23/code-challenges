numCasos = int(input())
ans = []
def contarEstrellas3N(sistemas:list, numUni:int)->int:
  estrellas = {}
  cont = 0
  for i in range(numUni):
    sistema = sistemas[i]
    for j in range(1, sistema+1):
      if sistema % j == 0:
        if j in estrellas:
          estrellas[j] = estrellas[j] + 1
        else:
          estrellas[j] = 1
  for key in estrellas:
    if estrellas[key] > 1:
      cont = cont + (estrellas[key]-1)
  return cont

for _ in range(numCasos):
  numUniv = int(input())
  sistemas = [int(x) for x in input().split()]
  ans.append(contarEstrellas3N(sistemas=sistemas, numUni=numUniv))

for a in ans:
  print(a)