tolerancia = int(input())
numTiemposCompas = int(input())

melodia = input().split()
ans = True

tiempos = {
  '1':1,
  '2':2,
  '4':4,
  '0': 0.5
}

for compas in melodia:
  sumTiempos = 0
  for nota in range(1, len(compas), 2):
    sumTiempos = sumTiempos + tiempos[compas[nota]]
  
  if sumTiempos > numTiemposCompas or sumTiempos < numTiemposCompas:
    tolerancia = tolerancia - 1

  if tolerancia == -1:
    ans = False
    break

if ans:
  print('ve por ella tigre')
else:
  print('circulando muchacho :(')