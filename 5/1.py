with open("input.txt", encoding="utf-8") as f:
    instructions = [token.strip("[]") for token in f.read().split()]

def create_append(val):
    def append(x):
        return val if x == '0' else x + val
    return append

def create_mul(val):
    def mul(x):
        return str(int(x) * int(val))
    return mul

def create_div(val):
    def div(x):
        return str(int(x) // int(val))
    return div

def create_replace(val1, val2):
    def replace(x):
        return x.replace(val1, val2)
    return replace

def to_oct(x):
    return f"{int(x):o}"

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

distinct_nums = set()
# One click
for a in functions:
    distinct_nums.add(int(a('0')))

# Two clicks
for a in functions:
    for b in functions:
        distinct_nums.add(int(b(a('0'))))

# Three clicks
for a in functions:
    for b in functions:
        for c in functions:
           distinct_nums.add(int(c(b(a('0')))))

print(sum(distinct_nums))
