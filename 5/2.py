import sys
sys.setrecursionlimit(100_000)

with open("input.txt", encoding="utf-8") as f:
    instructions = [token.strip("[]") for token in f.read().split()]

MAX_LEN = 4

def limit(x, new):
    return x if len(new) > MAX_LEN else new

def create_append(val):
    def append(x):
        return limit(x, val if x == '0' else x + val)
    return append

def create_mul(val):
    def mul(x):
        return limit(x, str(int(x) * int(val)))
    return mul

def create_div(val):
    def div(x):
        return str(int(x) // int(val))
    return div

def create_replace(val1, val2):
    def replace(x):
        return limit(x, x.replace(val1, val2))
    return replace

def to_oct(x):
    return limit(x, f"{int(x):o}")

def bksp(x):
    if len(x) == 1:
        return '0'
    return x[:-1]

def parse(instr):
    if instr.isdigit():
        return create_append(instr)
    elif instr.startswith('*'):
        return create_mul(instr[1:])
    elif instr.startswith('/'):
        return create_div(instr[1:])
    elif '->' in instr:
        a, b = instr.split('->')
        return create_replace(a, b)
    elif instr == 'oct':
        return to_oct
    elif instr == 'bksp':
        return bksp
    else:
        raise ValueError("Unknown instruction")
    

functions = []
for ins in instructions:
    functions.append(parse(ins))

def recursive_search(num, nums, fs):
    if int(num) in nums:
        return
    
    nums.add(int(num))

    for f in fs:
        recursive_search(f(num), nums, fs)

distinct_nums = set()

recursive_search('0', distinct_nums, functions)

print(sum(distinct_nums))

