import os
import numpy as np
from scipy.optimize import nnls
from copy import deepcopy

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input7.txt')

# Reading content of file
with open(input) as file:
    loc_instructions_raw = set(i[:-1] for i in file.readlines())

def parse_at(raw_instruction):
    split = raw_instruction.split(' is at ')
    point = split[0]
    loc = tuple(int(i) for i in split[1].split(','))
    return point, loc

def parse_between(raw_instruction):
    split = raw_instruction.split(' is between ')
    point = split[0]
    other_points = split[1].split(' and ')
    return point, other_points

def parse_from(raw_instruction):
    split = raw_instruction.split(' is ')
    split2 = split[1].split(' from ')
    point = split[0]
    other_point = split2[1]
    rel_loc = tuple(int(i) for i in split2[0].split(','))
    return point, other_point, rel_loc

def get_middle(p1,p2):
    return int(p1[0]+0.5*(p2[0]-p1[0])),int(p1[1]+0.5*(p2[1]-p1[1]))

def get_other_from_middle(p_middle,p):
    return int(p[0]+2*(p_middle[0]-p[0])),int(p[1]+2*(p_middle[1]-p[1]))

# Writing down any known locations
known_locations = {}
between_instructions = []
from_instructions = []
for l in loc_instructions_raw:
    if 'at' in l:
        point, loc = parse_at(l)
        known_locations[point] = loc
    elif 'from' in l:
        from_instructions.append(parse_from(l))
    elif 'between' in l:
        between_instructions.append(parse_between(l))
    else:
        raise ValueError('Instruction cannot be parsed')

# Looping through and updating positions step by step 

shovel_found = 0
barrel_found = 0
while 1:

    # Using from instructions on their own
    from_to_remove = []
    for parsed in from_instructions:
        point, other_point, rel_loc = parsed

        # Both points may already be known
        if point in known_locations and other_point in known_locations:
            from_to_remove.append(parsed)

        # if point is unknown, work out using other point
        elif other_point in known_locations:
            other_point_loc = known_locations[other_point]
            known_locations[point] = (other_point_loc[0]+rel_loc[0],other_point_loc[1]+rel_loc[1])
            from_to_remove.append(parsed)

        # if other point is unknown, work out using point
        elif point in known_locations:
            point_loc = known_locations[point]
            known_locations[other_point] = (point_loc[0]-rel_loc[0],point_loc[1]-rel_loc[1])
            from_to_remove.append(parsed)

    for i in from_to_remove:
        from_instructions.remove(i)

    # Using between instructions on their own
    between_to_remove = []
    for parsed in between_instructions:
        point, other_points = parsed

        # All 3 points may already be known
        if point in known_locations and other_point[0] in known_locations and other_point[1] in known_locations:
            between_to_remove.append(parsed)

        # If two points either side are known then figure out location of middle point
        elif other_points[0] in known_locations and other_points[1] in known_locations:
            other_point_loc1 = known_locations[other_points[0]]
            other_point_loc2 = known_locations[other_points[1]]
            middle = get_middle(other_point_loc1, other_point_loc2)
            known_locations[point] = (middle[0],middle[1])
            between_to_remove.append(parsed)

        # Middle point and another edge point are known
        elif point in known_locations and other_points[0] in known_locations:
            middle_point_loc = known_locations[point]
            other_point_loc = known_locations[other_points[0]]
            other_point_loc2 = get_other_from_middle(middle_point_loc, other_point_loc)
            known_locations[point] = (other_point_loc2[0],other_point_loc2[1])
            between_to_remove.append(parsed)

        # Middle point and another edge point are known
        elif point in known_locations and other_points[1] in known_locations:
            middle_point_loc = known_locations[point]
            other_point_loc = known_locations[other_points[1]]
            other_point_loc2 = get_other_from_middle(middle_point_loc, other_point_loc)
            known_locations[point] = (other_point_loc2[0],other_point_loc2[1])
            between_to_remove.append(parsed)

    for i in between_to_remove:
        between_instructions.remove(i)

    if 'SHOVEL' in known_locations and shovel_found==0:
        print(f'Shovel location: {known_locations['SHOVEL']}')
        shovel_found=1
    if 'X' in known_locations and shovel_found==0:
        print(f'Shovel location: {known_locations['X']}')
        barrel_found=1
    if shovel_found==1 and barrel_found==1:
        break

    if len(from_to_remove)==0 and len(between_to_remove)==0:
        print('############ No solution found ############')
        break

### PART 2 ###
# I have tested the vanilla solution above on locating X and it does not work. This approach centers on using each rule
# individually, only if there is a single unknown within each rule. The fact that X is not findable using this approach
# demonstrates that this approach is not sufficient here - therefore, there must be additional information held in the
# rules somewhere else.
#
# The logical conclusion of this is that using a number of rules in parallel can yield new information.
#
# Starting with the "from" rules - any number of these could be used with both unknowns, and they would never be able to
# provide anything concrete. Without at least one absolute position to anchor on, they would never fit into any solution.
# 
# Assuming some arbitrary number of "between" rules, each with two unknowns, does potentially present some new information.
# As does cases where we use from and between rules in conjunction - for example if we know one point in a between equation
# and the other two unknowns in a from equation, we can figure out the location of those remaining points.
#
# I've realised that this can probably be solved using linear algebra, which will inherrently account for any interactions
# between conditions, because I'm not confident I can code up every single one exhaustively, plus it's a simpler solution.
#
# I will potentially have multiple conditions for any given point, so the system will potentially be over-determined.
# In addition to that, there is no guarantee that all the points have a valid solution, so the system may also be rank-deficient
# np.linalg.lstsq can handle both of these, so I will use it to do the solving.

# 0. resetting puzzle info
known_locations = {}
between_instructions = []
from_instructions = []
for l in loc_instructions_raw:
    if 'at' in l:
        point, loc = parse_at(l)
        known_locations[point] = loc
    elif 'from' in l:
        from_instructions.append(parse_from(l))
    elif 'between' in l:
        between_instructions.append(parse_between(l))
    else:
        raise ValueError('Instruction cannot be parsed')

# 1. Identify all points - an ordered list of all points is required to set up the equations
all_points = set()
for p in known_locations.keys():
    all_points.add(p)
for p1,p2,o in from_instructions:
    all_points.add(p1)
    all_points.add(p2)
for p,ps in between_instructions:
    all_points.add(p)
    all_points.add(ps[0])
    all_points.add(ps[1])
all_points=list(all_points)

# 2. Setting up matricies A and B where AX=B
#    - X is the 2xN matrix that will be our solution (N= number of points)
#    - A is an NxM matrix (M=number of conditions)
#    - B is a 2xN matrix
N=len(all_points)
A=[]
B=[]
for p,l in known_locations.items():
    p_index = all_points.index(p)
    A.append([1 if i==p_index else 0 for i in range(N)])
    B.append([l[0],l[1]])

for p1,p2,diff in from_instructions:
    p_dict = {all_points.index(p1):1,all_points.index(p2):-1}
    A.append([p_dict.get(i,0) for i in range(N)])
    B.append([diff[0],diff[1]])

for p,ps in between_instructions:
    p_dict = {all_points.index(p):-2,all_points.index(ps[0]):1,all_points.index(ps[1]):1}
    A.append([p_dict.get(i,0) for i in range(N)])
    B.append([0,0])

solutions,_,_,_ = np.linalg.lstsq(A,B)
shovel_index = all_points.index('SHOVEL')
barrel_index = all_points.index('X')

print(f'Shovel:{[round(i) for i in solutions[shovel_index]]}')
print(f'Barrel:{[round(i) for i in solutions[barrel_index]]}')