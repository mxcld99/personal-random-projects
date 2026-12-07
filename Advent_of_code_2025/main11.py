import os
from functools import lru_cache
import time as t

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input11.txt')

# Reading content of file
with open(input) as file:
    lines = [i[:-1].split(' ') for i in file.readlines()]

nodes = dict((i[0][:-1] ,i[1:]) for i in lines)

for k,v in nodes.items():
    print(k,v)
    break

# Could trim down the network
# Any cases with one input and one output can be reduced.Not gonna go to the effort outright though...

######################
## Part 1
######################

# I'm thinking that recursion is another good idea here
# A depth-first search
# Can use solution for the problem 7 pt 2 here

@lru_cache
def get_num_of_paths(current_node):

    total_paths = 0

    # Have we reached the reactor, if so, +1 to path
    if current_node == 'out':
        return 1
    
    # If not, cycle through all subsequent nodes
    for new_node in nodes[current_node]:
        total_paths += get_num_of_paths(new_node)
            
    return total_paths

total_paths_to_out = get_num_of_paths('you')

print('PRINT 1: ',total_paths_to_out)


######################
## Part 2
######################