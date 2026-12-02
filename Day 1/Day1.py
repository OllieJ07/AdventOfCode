import csv
from collections import Counter
import math

list = []

with open ("List.csv", encoding="utf-8-sig") as csvfile:
    rdr = csv.reader(csvfile)
    for row in rdr:
        list.append(row[0])

count = Counter(list)
res = count.most_common(3)

mcd = []
for num, count in res:
    mcd.append(int(num))

prod_of_mcd = math.prod(mcd)
print(mcd)
print(prod_of_mcd)


least_count = Counter(list)
least_res = least_count.most_common()[-3:]

lcd = []
for num1, count1 in least_res:
    lcd.append(int(num1))
    
prod_of_lcd = math.prod(lcd)
print(lcd)
print(prod_of_lcd)