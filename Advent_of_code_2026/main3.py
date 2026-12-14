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

# In order to look for squares at other rotations, the search at each point needs to be a bit more exhaustive
# The search now needs to pair each square up and test more than just those on the same row

def check_square_diagonal(p1,p2,forest,forest_rows):
    row_diff = p2[0]-p1[0]
    col_diff = p2[1]-p1[1]

    new_point1 = [p1[0]+col_diff,p1[1]-row_diff]
    new_point2 = [p2[0]+col_diff,p2[1]-row_diff]

    if new_point1[1]<0 or new_point2[0]>=forest_rows:
        return 0

    return 1 if forest[new_point1[0]][new_point1[1]]=='#' and forest[new_point2[0]][new_point2[1]]=='#' else 0


# For all trees in the array, except for the lowest two rows...
square_count_diagonal = 0
for r,row in enumerate(forest[:-2]):
    for c,tree in enumerate(row):
        if tree!='#':
            continue

        # Searching subarray directly to the right and down from the current tree
        for rs,srow in enumerate(forest[r+1:], start=r+1):
            for cs, stree in enumerate(srow[c+1:], start=c+1):
                if stree!='#' or r>=forest_rows-2:
                    continue
                square_count_diagonal += check_square_diagonal([r,c],[rs,cs],forest,forest_rows)

### PART 2 ###
print(square_count_diagonal)
print(square_count_diagonal+square_count)



