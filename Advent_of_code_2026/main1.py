import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input1.txt')

# Reading content of file
with open(input) as file:
    crates = file.readlines()

# Removing carriage returns
crates = [i[:-1] for i in crates]
crate_count = {}

# Counting the number of crates with each ID
for crate in crates:
    crate_count[crate] = crate_count.get(crate,0) + 1

# Getting the crates with the largest counts
crate_count_list = [(i,j) for i,j in crate_count.items()]

# Sorting the crates
sorted_crates = sorted(crate_count.items(), key= lambda c:c[1],reverse=True)

##### Part 1 #####
out = 1
for id,cnt in sorted_crates[:3]:
    out *= int(id)
print(out)


##### Part 2 #####
out = 1
for id,cnt in sorted_crates[-3:]:
    out *= int(id)
    print(id)
print(out)