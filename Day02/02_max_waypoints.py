filename = './Day02/input.txt'
verbose = 1

with open(filename, 'r') as f:
    # lines = f.readlines()
    line = f.readline()

if verbose >= 2:
    print(f'Line read: {line}')

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

# itemize number of colors within the program
program_dict = {}
for char in pattern:
    program_dict[char] = 0

for char in line:
    program_dict[char] = program_dict[char] + 1
if verbose  >= 2:
    print(program_dict)

program_order = []
unused = pattern.copy()
steps_list = []
idx = 0 # starting point for the order
while len(unused) > 0:
    unused.remove(pattern[idx])
    if program_dict[pattern[idx]] > 0:
        if idx == 0: # gotta add the first 6 steps for "r"
            steps_list.append(6)
        if verbose >= 2:
            print(f'Adding {pattern[idx]} to program_order')
        program_order.append(pattern[idx])
        next_try = (idx + len(pattern) - 1) % len(pattern) # roll to the furthest possible color in the pattern
        while next_try != idx:
            if (program_dict[pattern[next_try]] > 0) and (next_try not in program_order):
                steps_list.append((next_try+6 - idx) % len(pattern))
                idx = next_try
                break
            else:
                if verbose >= 2:
                    print(f"{pattern[next_try]} doesn't occur")
                unused.remove(pattern[next_try])
                next_try = (next_try + len(pattern) - 1) % len(pattern) # roll to the next furthest possible
        if verbose >= 2:
            print(f'current program_order: {program_order}')
            print(f'current steps_list: {steps_list}')
# drop the erroneos final step
steps_list.pop()

if verbose >= 1:
    print(f'program_order: {program_order}')
    print(f'steps_list: {steps_list}')
    print('--------------------------')

# run through the new program
steps = 0
for a, color in enumerate(program_order):
    if verbose >= 2:
        print(f'{color}: {program_dict[color]} occurences')
        print(f'num_steps to start: {steps}')
    steps += steps_list[a]
    steps += (program_dict[color] - 1) * 6
    if verbose >= 2:
        print(f'num_steps after {color}: {steps}')

print(f"Total steps taken: {steps}")