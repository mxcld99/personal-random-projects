import os
from functools import lru_cache

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input9.txt')

# Reading content of file
with open(input) as file:
    lines = [[int(j) for j in i[:-1].split(',')] for i in file.readlines()]

####################
## Part 1
####################

# Just going to brute force this...easy enough

# Getting rectangle size
def get_rectangle(b1,b2):
    out = 1
    for a,b in zip(b1,b2):
        out*=abs(a-b)+1
    return out

# Sizing all possible rectangles
comps = []
for c1,coord1 in enumerate(lines):
    for c2,coord2 in enumerate(lines[:c1]):
        comps.append(get_rectangle(coord1,coord2))

# Getting largest rectangle
print('PART 1: ',max(comps))


####################
## Part 2
####################

# Sizing up the problem
print('MAX x: ',max([i[0] for i in lines]))
print('MAX y: ',max([i[1] for i in lines]))
print('MIN x: ',min([i[0] for i in lines]))
print('MIN y: ',min([i[1] for i in lines]))
print('GRID SIZE: ', (max([i[1] for i in lines])-min([i[1] for i in lines]))*(max([i[0] for i in lines])-min([i[0] for i in lines])))

# So ~10 billion squares in the grid, so brute force calculating what each square is
# then runnning through square combos top to bottom to see the largest with only green may not be practical.

# The problem infers that the tiles form a complete "circuit" beause the inside of the points is green
# The challenge comes when we try to define what the "inside" is