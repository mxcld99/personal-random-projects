import os
import itertools

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input5.txt')

# Reading content of file
with open(input) as file:
    operations = [i[1:-1] for i in [i[:-1] for i in file.readlines()][0].split(' ')]

def oct_operation(num):
    if num ==0:
        return 0
    out = ''
    order = 0
    while num > 0:
        operator = 8**order
        digit = (num//operator) - (num//(operator*8))*8
        out+=str(digit)
        num-=digit*operator
        order+=1

    return int(out[::-1])

def arrow_operation(num,n1,n2):
    if num ==0:
        return n2 if n1==0 else 0
    out = ''
    order = 0
    while num > 0:
        operator = 10**order
        digit = (num//operator) - (num//(operator*10))*10
        out+= str(n2) if digit==n1 else str(digit)
        order += 1
        num-=digit*operator
    return int(out[::-1])

def create_specific_operator(operator_text):
    if operator_text=='bksp':
        return lambda n : n//10
    elif operator_text=='oct':
        return oct_operation
    elif '->' in operator_text:
        ops = operator_text.split('->')
        return lambda n : arrow_operation(n,int(ops[0]),int(ops[1]))
    elif '*' in operator_text:
        return lambda n : n*int(operator_text[1:])
    elif '/' in operator_text:
        return lambda n : n//int(operator_text[1:])
    else:
        return lambda n : (n*10)+int(operator_text)

operating_functions = []
for operation in operations:
    operating_functions.append(create_specific_operator(operation))

reachable_nums = set()
for button_presses in range(1,4,1):
    for perm in itertools.product(operating_functions,repeat=button_presses):
        final = 0
        for operator in perm:
            final = operator(final)
        reachable_nums.add(final)

### PART 1 ###
print(sum(reachable_nums))