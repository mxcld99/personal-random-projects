import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input3.txt')

# Reading content of file
with open(input) as file:
    forest = [list(i[:-1]) for i in file.readlines()]

# The coordinates of all a square's verticies can be determined from two of it's vertices, given the symmetry.
# As a result, the algorithm to find all squares only needs to find some way of running through each valid combination of
# two points that can make a square, and check whether the other vertices are present to complete it.
#
# One way of doing this is to go by row and check every combination of points in that row to see if they make a square.
# This will be done by treating these points as the two uppermost, then looking for the other two points lower down in the
# forest.

def check_square(p1x,p2x,row,forest,forest_rows):
    side_length = p2x-p1x
    new_row = row+side_length
    if new_row >= forest_rows:
        return 0
    return 1 if forest[new_row][p1x]=='#' and forest[new_row][p2x]=='#' else 0

square_count = 0
forest_rows = len(forest)
for r,row in enumerate(forest):

    # Getting all tree positions in the row
    tree_positions = []
    for c,tree_state in enumerate(row):
        if tree_state == '#':
            tree_positions.append(c)

    # Running through all combos of positions and checking squares
    for i,tree_position1 in enumerate(tree_positions[:-1]):
        for tree_position2 in tree_positions[i+1:]:
            square_count += check_square(tree_position1,tree_position2,r,forest,forest_rows)

### PART 1 ###
print(square_count)


# The same kind of algorithm can be used to look for rotated squares too.
# Instead of 