import os
import copy
import numpy as np

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input8.txt')

# Reading content of file
with open(input) as file:
    file_lines = [i[:-1] for i in file.readlines()]

seed = file_lines[0].split('Seed: ')[-1]
pass_start = int(file_lines[1].split('Password start: ')[-1])
pass_length = int(file_lines[2].split('Password length: ')[-1])
start_index = pass_start-1
end_index = start_index+pass_length

N = 1
while len(seed)<end_index:
    # print(f'Start (N={N}) :{seed}')
    to_add = seed[N-1:2*N-1]
    # print(f'To add (N={N}) :{to_add}')
    seed+=to_add[::-1]
    N+=1
    # print(f'End (N={N}) :{seed}')

### PART 1 ###
print(seed[start_index:end_index])

# Part 2 is not possible to brute force. Need an algorithm to solve analytically