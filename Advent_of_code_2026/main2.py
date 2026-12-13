import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input2.txt')

# Reading content of file
with open(input) as file:
    program = file.readlines()[0][:-1]

# Order goes roygbv, so r=0, o=1, etc.
colour_dict = {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6}

current_pos = 1
distance_moved = 0

colour_count_dict = {}

def get_distance_moved(current_pos,new_pos):
    return new_pos-current_pos if new_pos>current_pos else 6-current_pos+new_pos

# Movements repeat every 6 colours
for move in program:
    new_pos = colour_dict[move]
    distance_moved += get_distance_moved(current_pos,new_pos)
    current_pos = new_pos

    colour_count_dict[move] = colour_count_dict.get(move,0) + 1

### PART 1 ###
print(distance_moved)

### PART 2 ###
# The longest distance is always going to be to the next waypoint of the same colour
# , so the optimal solution will group all waypoints together. Therefore, the only choice we have here is
# how to have each colour in it's own distinct block.
# 
# The formula for the longest possible distance will be made up of:
# - [6*(N_c-1) for all c, where c is each colour, and N_c is the number of times that colour occurs],
#   which comes from any movement within each block.
# - Some additional factor accounting for movement between blocks. This will depend on how many colours and which are present.
#
# Given that we are optimising for the longest journey, the jumps between coloured blocks must be arranged such that the
# gap between each block is maximised. This problem is analagous to asking the optimal arrangement of any set of single
# coloured blocks, and therefore that this additional factor is equivalent to the distance travelled in that case.
# 
# Besides moving to the next identical block, the next best option is to move to the block equivalent to the one occuring
# directly before it, then the one two blocks before etc. This points to the problem being answerable by arranging the existing
# blocks in the order they occur, then moving backwards through the list, appending effective distances to the running total,
# which is analagous to the distance added when moving to that prior block.
# 
# Given this is a circular series, the smallest value of all possible moves must be eliminated.
#
# (appreciate that for my specific input this can be made a lot simpler, but wanted to make this more hollistic of a solution)

intra_block_total = 6*sum(i-1 for i in colour_count_dict.values())

all_blocks = sorted([colour_dict[i] for i in colour_count_dict.keys()])
inter_block_total = sum(sorted(get_distance_moved(j,all_blocks[-1] if i==0 else all_blocks[i-1]) for i,j in enumerate(all_blocks))[1:])

print(inter_block_total+intra_block_total+max(all_blocks)-1)