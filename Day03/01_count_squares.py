filename = './Day03/sample1.txt'
verbose = 3

with open(filename, 'r') as f:
    lines = f.readlines()
    
if verbose >= 3:
    print("Map read from file:" )
    for line in lines:
        print(line.strip())