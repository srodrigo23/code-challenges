
# 5 20
# 1981 1982 1983 1986 1988 1992 1993 1993 1994 1996 1997 1998 1999 2000 2000 2001 2005 2006 2010 2011
Y, P = [int(x) for x in input().split()]
years = [int(x) for x in input().split()]

first_year = years[0]
last_year = years[len(years)-1]

counterYears = [0 for x in range(first_year, last_year+1)]
# counterYears = [0 for _ in range(0,last_year-first_year+1)]
years_range = []
suma = []
for year in years:
  counterYears[year-first_year] = counterYears[year-first_year] + 1
posI = 0
# for _ in range((last_year-first_year)//Y):
for y in range(first_year, last_year-Y): # 1981, ... (2011)-5
  years_range.append((y, y+Y-1))
  suma.append(sum(counterYears[posI:posI+Y]))
  posI = posI + 1

max_group_index = suma.index(max(suma))
print(suma[max_group_index], years_range[max_group_index][0], years_range[max_group_index][1], end='')