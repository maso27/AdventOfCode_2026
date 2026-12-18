filename = './Day02/input.txt'
verbose = 1

with open(filename, 'r') as f:
    # lines = f.readlines()
    line = f.readline()

if verbose >= 2:
    print(f'Line read: {line}')

pattern = 'roygbv'
location = 0
steps = 0
for char in line:
    # take one step automatically
    location = (location + 1) % len(pattern)
    steps += 1
    if verbose >=2:
        print(f'comparing {pattern[location]} with {char}')
    while pattern[location] != char:
        if verbose >= 2:
            print(f'pattern[{location}] = {pattern[location]} does not match {char}')
        location = (location + 1) % len(pattern)
        steps += 1
    if verbose >= 2:
        print(f'pattern[{location}] = {pattern[location]} matches {char}')
        print(f'steps so far: {steps}')
print(f'Total steps taken: {steps}')