import os
import copy
import math

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input9.txt')

# Reading content of file
with open(input) as file:
    circuit_grid = [list(i[:-1]) for i in file.readlines()]

# is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# F connects to the tile below it and the tile to the right.
# 7 connects to the tile below it and the tile to the left.
# L connects to the tile above it and the tile to the right.
# J connects to the tile above it and the tile to the left.

# Dict describing what relative tiles a given connector connects to
connector_dict = {'|':((1,0),(-1,0)),'-':((0,1),(0,-1)),'F':((1,0),(0,1)),'7':((1,0),(0,-1)),'L':((-1,0),(0,1)),'J':((-1,0),(0,-1))}
reverse_connector_dict = dict((j,i) for i,j in connector_dict.items())

# We can deduce the type of a damaged connector by looking at the connectors around it.
# There are two rules to keep in mind:
# 1. If another connector points into a given damaged connector, one of it's connections must be in that direction
# 2. If an obstruction, a non-connecting edge, or a grid edge is on one side, it cannot point in that direction
#
# If any combination of the above rules results in the possible directions for a valid connector reaching count 2, then
# it only has one possibile type.
# The search will iterate through the grid until no changes are made.


# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print. 
connector_print_dict = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}
def get_printing_time(type,row,col):
    position_factor = 1 + row + (1000*col)
    return position_factor*connector_print_dict[type]


def get_print_time(row, col, grid):

    # Must be a damaged connector
    if not grid[row][col] == '.':
        return 0
    
    connector_type = collapse_connector_type(row,col,grid)
    if connector_type=='.':
        return 0

    # Update grid
    grid[row][col] = connector_type
    print_time = get_printing_time(connector_type,row,col)
    return print_time


def collapse_connector_type(row,col,grid):
    possible_connections = [(1,0),(0,1),(-1,0),(0,-1)]
    final_connections = []
    for possible_connection in tuple(possible_connections):

        check_value = check_connection(row,col,possible_connection,grid)
        if check_value==1:
            final_connections.append(possible_connection)
            possible_connections.remove(possible_connection)
        elif check_value==-1:
            possible_connections.remove(possible_connection)

    if len(final_connections) == 2:
        first_poss =  reverse_connector_dict.get(tuple(final_connections),-1)
        return reverse_connector_dict[tuple(final_connections[::-1])] if first_poss == -1 else first_poss
    elif len(final_connections)==1 and len(possible_connections)==1:
        first_poss =  reverse_connector_dict.get((final_connections[0],possible_connections[0]),-1)
        return  reverse_connector_dict[possible_connections[0],(final_connections[0])] if first_poss == -1 else first_poss
    elif len(possible_connections) == 2 and len(final_connections)==0:
        first_poss =  reverse_connector_dict.get(tuple(possible_connections),-1)
        return  reverse_connector_dict[tuple(possible_connections[::-1])] if first_poss == -1 else first_poss

    return '.'

def check_connection(row,col,possible_connection,grid):
    new_row = row+possible_connection[0]
    new_col = col+possible_connection[1]
    grid_rows = len(grid)
    grid_cols = len(grid[0])

    if new_row<0 or new_col<0 or new_row>=grid_rows or new_col>=grid_cols:
        return -1
    
    new_connector = grid[new_row][new_col]


    if new_connector=='.':
        return 0
    elif new_connector =='#':
        return -1

    opposite_connection = (-possible_connection[0],-possible_connection[1])
    new_connector_connections = connector_dict[new_connector]
    if opposite_connection in new_connector_connections:
        return 1
    else:
        return -1


base_print_time = 0
for ir,r in enumerate(circuit_grid):
    for ic,c in enumerate(r):
        if not c in ('.','#'):
            base_print_time+=get_printing_time(c,ir,ic)

# Looping through grid until no more print time is added
total_print_time = 0
while 1:
    iteration_print_time = 0
    for ir,r in enumerate(circuit_grid):
        for ic,c in enumerate(r):
            iteration_print_time += get_print_time(ir,ic,circuit_grid)
    if iteration_print_time==0:
        break
    total_print_time+=iteration_print_time


# Viewing grid
with open('new_grid.txt','w') as f:
    for r in circuit_grid:
        for c in r:
            f.write(c)
        f.write('\n')

print(total_print_time)
print(base_print_time)
print(total_print_time+base_print_time)