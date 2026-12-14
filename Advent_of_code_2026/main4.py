import os
from itertools import permutations

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input4.txt')

# Reading content of file
with open(input) as file:
    barcodes = [i[:-1] for i in file.readlines()]


def test_program(program,start_point,barcode,length):
    first_cut = barcode[start_point:]
    to_test = first_cut if len(first_cut)<=length else first_cut[:length]
    for pi,b in enumerate(to_test):
        if b == '?':
            continue
        program_val = program[pi]
        if program_val == '':
            program[pi] = b
        elif program_val != b:
            return False
    return True

def test_instruction_length(barcode, length, len_barcode):
    program = length*['']
    for i in range(0,len_barcode,length):
        test_result = test_program(program,i,barcode,length)
        if not test_result:
            return False
    return True

def get_min_instructions(barcode):
    len_barcode = len(barcode)
    for i in range(1,len_barcode+1):
        if test_instruction_length(barcode,i,len_barcode):
            return i
    return len_barcode

total_instructions = 0
for barcode in barcodes:
    total_instructions += get_min_instructions(barcode)

### PART 1 ###
print(total_instructions)

### PART 2 ###
full_barcode = ''
for barcode in barcodes:
    full_barcode+=barcode
print(get_min_instructions(full_barcode))