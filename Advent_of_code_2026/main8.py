import os
import copy
import math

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

# Gives the largest of the two solutions for a given quadratic
def solve_quadratic(a,b,c):
    return (-b+math.sqrt(b**2-(4*a*c)))/(2*a)

def get_sum_of_1_to_N(N):
    return int(N*(N+1)/2)

# Gives the index of the first digit in a given block
def get_block_starting_coord(block_no):
    return get_sum_of_1_to_N(block_no-1)+1

# Getting the block no. and the index within that block that a given character in the password sits at
def get_block_coords(index):
    upper_bound = solve_quadratic(1,-1,-2*index)
    upper_bound_int = int(upper_bound)
    block_membership = upper_bound_int-1 if upper_bound_int==upper_bound else upper_bound_int
    index_in_block = index-get_block_starting_coord(block_membership)
    return block_membership, index_in_block

# For a given range of indexes in the password, what blocks make them up (ignoring seed)
def get_all_blocks_in_range(start_index,end_index):
    start_membership, start_index_in_block = get_block_coords(start_index)
    end_membership, end_index_in_block = get_block_coords(end_index)
    return list(range(start_membership,end_membership+1)),start_index_in_block,end_index_in_block

# For a given range of indexes in the password, what blocks make them up (accounting for seed being present at start)
def get_all_blocks_in_range_incl_seed(start_index,end_index,seed_len):
    block_membership = []
    start_index_in_block = -1
    if start_index<=seed_len:
        if end_index<=seed_len:
            return [0],start_index-1,end_index-1
        else:
            block_membership.append(0)
            start_index_in_block = start_index-1
            start_index_shifted = 1
    else:
        start_index_shifted = start_index-seed_len
    end_index_shifted = end_index-seed_len
    blocks,s,e = get_all_blocks_in_range(start_index_shifted,end_index_shifted)
    return block_membership+blocks, s if start_index_in_block==-1 else start_index_in_block, e

# For a given part of a block, where are it's characters pulled from earlier in the password
# , remembering the reverse of the block is taken, so it starts at the end of the block
def get_range_origin_coords(block,start_index_in_block,end_index_in_block):
    end_of_block_origin = block+block-1
    end_of_chunk = end_of_block_origin-start_index_in_block
    start_of_chunk = end_of_chunk+start_index_in_block-end_index_in_block
    return start_of_chunk, end_of_chunk

# ############ TESTS ############
# for i in range(1,100000):
#     N,_ = get_block_coords(i)
#     lower = get_block_starting_coord(N)
#     upper = get_block_starting_coord(N+1)
#     # print(N,lower,upper)
#     assert  i>=lower and i<upper
# print('PASS')

# s = 23
# e = 25
# sl = 5
# print(get_all_blocks_in_range_incl_seed(s,e,sl))

# print(get_range_origin_coords(15,8,10))
# ##############################

# Recursive function
def get_block(start_index,end_index,seed,seed_len):

    blocks, start, end = get_all_blocks_in_range_incl_seed(start_index,end_index,seed_len)
    # print(f'Start of func: {blocks,start,end}')
    if len(blocks)==1 and blocks[0]==0:
        # print(f'Seed return: {seed[start:end+1]}, {start,end}')
        return seed[start:end+1]

    component = ''
    total_blocks = len(blocks)
    for i,block in enumerate(blocks,start=1):
        if block==0:
            component+=get_block(start+1,seed_len,seed,seed_len)
        else:
            start_index_in_block = start if i==1 else 0
            end_index_in_block = end if i==total_blocks else block-1
            start_of_chunk, end_of_chunk = get_range_origin_coords(block,start_index_in_block,end_index_in_block)
            # print(f'New chunk identified: {start_of_chunk,end_of_chunk}, (block:{block}, block indices: {start_index_in_block,end_index_in_block})')
            component+=get_block(start_of_chunk,end_of_chunk,seed,seed_len)[::-1]
    return component

# ####### TEST ######
# # Against small example
# start_index = 12
# end_index = 17
# seed = 'abcd'
# seed_len=len(seed)
# print(get_block(start_index,end_index,seed,seed_len))
# ###################

####### TEST ######
# Against first part - does it give the same answer
start_index = pass_start
end_index = start_index+pass_length-1 # end index is now inclusive
seed = file_lines[0].split('Seed: ')[-1]
seed_len=len(seed)
print(get_block(start_index,end_index,seed,seed_len))
###################
    
seed = file_lines[0].split('Seed: ')[-1]
seed_len = len(seed)
pass_start = 100000000000000 + pass_start
start_index = pass_start
end_index = start_index+pass_length-1

print(get_block(start_index,end_index,seed,seed_len))