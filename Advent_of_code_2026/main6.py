import os
import copy
import numpy as np

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input6.txt')

# Reading content of file
with open(input) as file:
    light_pos_strings = [i[:-1] for i in file.readlines()]

# Parsing into usable format
light_pos_dict = {}
for light_pos_string in light_pos_strings:
    split = light_pos_string.split('-')
    light_pos_dict[split[0]] = set(split[1].split(','))

# Completing every light's individual list
for light, light_list in [(i,j) for i,j in light_pos_dict.items()]:
    for new_light in light_list:
        if new_light in light_pos_dict:
            light_pos_dict[new_light].add(light)
        else:
            light_pos_dict[new_light] = {light}

# Sorting lights into types
corner_lights = {}
edge_lights = {}
inner_lights = {}
for light,light_set in light_pos_dict.items():
    adjacent_count = len(light_set)
    if adjacent_count == 4:
        inner_lights[light] = light_set
    elif adjacent_count == 3:
        edge_lights[light] = light_set
    elif adjacent_count ==2:
        corner_lights[light] = light_set
    else:
        raise ValueError(f"light {light} could not be categorised - set: {light_set}")

inner_lights_temp = copy.deepcopy(inner_lights)

# Just need to find which lights run the diagonal from the corner to find the centre one
start_light = list(corner_lights.keys())[0]
current_pair = corner_lights[start_light]
current_light = start_light
for i in range(20):
    for inner_light,adjacent_set in inner_lights_temp.items():
        to_add = []
        matches = 0
        for adj in adjacent_set:
            if adj in current_pair:
                matches+=1
            else:
                to_add.append(adj)
        if matches == 2:
            current_pair = to_add
            current_light = inner_light
            del inner_lights_temp[inner_light]
            break

### PART 1 ###
print(inner_light)


# Creating blank array
grid_side_length = int(len(light_pos_dict)**0.5)
grid = [['.' for i in range(grid_side_length)] for i in range(grid_side_length)]

# Completing the top two rows of the grid, with a random starting corner

# 1. Fitting the first corner into the grid
start_light = list(corner_lights.keys())[0]
current_pair = corner_lights[start_light]
del corner_lights[start_light]
grid[0][0] = start_light
grid[0][1] = current_pair.pop()
grid[1][0] = current_pair.pop()

# 2. Fitting successive edges into the grid
for i in range(1,grid_side_length-2):
    update = 0
    this_light = grid[0][i]
    left_light = grid[0][i-1]
    adjacent_lights = edge_lights[this_light]
    adjacent_lights.remove(left_light)
    for adjacent_light in adjacent_lights:
        if adjacent_light in edge_lights:
            next_light = adjacent_light
        else:
            bottom_light = adjacent_light
            update = 1
    del edge_lights[this_light]
    grid[1][i] = bottom_light
    grid[0][i+1] = next_light

####### DEBUGGING #######
def draw_grid():
    with open('draw_grid6.txt','w') as f:
        for r in grid:
            for c in r:
                f.write(c.ljust(5))
            f.write('\n')
#########################

# 3. Fitting the final corner piece
for l,a in corner_lights.items():
    if grid[0][grid_side_length-2] in a:
        grid[0][grid_side_length-1] = l
        a.remove(grid[0][grid_side_length-2])
        grid[1][grid_side_length-1] = a.pop()

# 4. Filling the final gap
final_light_adjs = edge_lights[grid[0][grid_side_length-2]]
final_light_adjs.remove(grid[0][grid_side_length-1])
final_light_adjs.remove(grid[0][grid_side_length-3])
grid[1][grid_side_length-2] = final_light_adjs.pop()
del edge_lights[grid[0][grid_side_length-2]]



# Now iterating through the rest of the grid to complete it
def fit_edge(position,edge_type='left'):
    light_id = grid[position[0]][position[1]]
    adj_set = edge_lights[light_id]
    adj_set.remove(grid[position[0]-1][position[1]]) # remove above
    adj_set.remove(grid[position[0]][position[1]+(1 if edge_type=='left' else -1)]) # remove adjacent
    grid[position[0]+1][position[1]] = adj_set.pop()
    del edge_lights[light_id]

def fit_inner(position):
    light_id = grid[position[0]][position[1]]
    adj_set = inner_lights[light_id]
    adj_set.remove(grid[position[0]-1][position[1]]) # remove above
    adj_set.remove(grid[position[0]][position[1]+1]) # remove adjacent
    adj_set.remove(grid[position[0]][position[1]-1]) # remove adjacent
    grid[position[0]+1][position[1]] = adj_set.pop()
    del inner_lights[light_id]

for i in range(1,grid_side_length-1):
    fit_edge([i,0],edge_type='left')
    fit_edge([i,grid_side_length-1],edge_type='right')
    for j in range(1,grid_side_length-1):
        fit_inner([i,j])

draw_grid()

# Finding location of 1,2,3 and 2026 in the grid
to_find = ['1','2','3','2026']
locations = {}
for ir,r in enumerate(grid):
    for ic,c in enumerate(r):
        for n in to_find:
            if c == n:
                locations[n] = [ir,ic]

# Comparing the 2 -> 1 and 3 -> 1 vector in both coordinate systems
actual_coords = {'1':[47,30],'2':[29,59],'3':[56,35]}
one_to_two_diff_actual = [actual_coords['1'][0]-actual_coords['2'][0],actual_coords['1'][1]-actual_coords['2'][1]]
one_to_two_diff_grid = [locations['1'][0]-locations['2'][0],locations['1'][1]-locations['2'][1]]

one_to_three_diff_actual = [actual_coords['1'][0]-actual_coords['3'][0],actual_coords['1'][1]-actual_coords['3'][1]]
one_to_three_diff_grid = [locations['1'][0]-locations['3'][0],locations['1'][1]-locations['3'][1]]

# Solving linear algebra equation to get transformation matrix
A_T = np.array([one_to_two_diff_grid, one_to_three_diff_grid])
B_T = np.array([one_to_two_diff_actual, one_to_three_diff_actual])
T = np.linalg.solve(A_T, B_T).T

# Getting constant offset
raw_point_one = T@locations['1']
offsets = actual_coords['1'] - raw_point_one

# Applying transformations to get the final point
print(T@locations['2026'] + offsets)