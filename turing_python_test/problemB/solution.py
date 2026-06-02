
pathern = ["5", "-2", "4", "C", "D", "9", "+", "+"]

def baseball_game(pathern:str)->int:

  points = []

  for p in pathern:
    if p.isdigit() or '-' in p:
      points.append(int(p))

    if p=='C':
      del points[-1]
    if p=='D':
      points.append(points[-1]*2)
    if p=='+':
      points.append(points[-1] + points[-2])

  return sum(points)

print(baseball_game(pathern=pathern))

def alt_subsequence_best(X: List[int]) -> int:
    count_0 = 1
    count_1 = 1
    for i in range(1, len(X)):
        if X[i] == 0:
            count_0 = count_1 + 1
        else:
            count_1 = count_0 + 1
    return max(count_0, count_1)


def alt_subsequence_best(X: List[int]) -> int:
    n = len(X)
    dp_0 = [1] * n
    dp_1 = [1] * n
    
    for i in range(1, n):
        if X[i] == 0:
            dp_0[i] = dp_1[i-1] + 1
            dp_1[i] = dp_0[i-1]
        else:
            dp_1[i] = dp_0[i-1] + 1
            dp_0[i] = dp_1[i-1]
    
    return max(dp_0[-1], dp_1[-1])