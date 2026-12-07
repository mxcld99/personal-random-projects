import os
import time as t

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
input = os.path.join(os.getcwd(),'input12.txt')

# Reading content of file
with open(input) as file:
    lines = [i[:-1].split(' ') for i in file.readlines()]