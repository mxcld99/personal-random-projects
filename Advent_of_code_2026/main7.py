import os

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

while 1:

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

    if 'SHOVEL' in known_locations:
        print(f'Shovel location: {known_locations['SHOVEL']}')
        break

    if len(from_to_remove)==0 and len(between_to_remove)==0:
        raise ValueError('No solution found')



