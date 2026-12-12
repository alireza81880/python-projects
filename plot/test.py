

import csv, sys
filename = 'gread.csv'
with open(filename, newline='') as f:
    r = csv.reader(f)
    for ro in r:
        print(ro)

