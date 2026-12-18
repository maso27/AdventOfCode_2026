filename = './Day01/input.txt'
verbose = 1
TOPMOST = False # Check top or bottom 3 inventory items

import operator

with open(filename, 'r') as f:
    lines = f.readlines()
if verbose >= 2:
    print(f'Total lines read: {len(lines)}')

things = {}
# identify how many of each thing there is
for line in lines:
    id = int(line.strip())
    if id in things:
        things[id] += 1
    else:
        things[id] = 1

if verbose >= 2:
    print(f'Inventory: {things}')

# sort in descending order of quantities
sorted_things = sorted(things.items(), key=operator.itemgetter(1), reverse=TOPMOST)
if verbose >= 2:
    print(f'Sorted Inventory: {sorted_things}')

multiplied = 1
for a in range(3):
    if verbose >= 1:
        print(f'Top {a+1} item: {sorted_things[a][0]} with quantity {sorted_things[a][1]}')
    multiplied *= sorted_things[a][0]

print(f'Top 3 Multiplied: {multiplied}')