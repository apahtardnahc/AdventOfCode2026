# Need the input data 
# we then sort into a map of key value 
# key is the waypoint and value is the number of them 

# we then go through standard roygbv or something 
# if we're on r then we go to r and if we're on o we go to o y to y etc 
# r to v would be the next 

# could make manual mapping of each waypoints greatest distance 
# or hard code it i.e. r to x - r o y g b v etc 

a = []
b = ['r', 'o', 'y', 'g', 'b', 'v']

#dictionary 
c = {}
# read file function 
def read_file():
    with open("../day2input.txt", encoding="utf-8") as f:
        for line in f:
            # iterate through length of line and add to an array 
            for l in line:
                # We know that the value is one of r o y g b v 
                if(l in b):
                    a.append(l)
                    if(l not in c):
                        c.update({l:1})
                    else:
                        new_count = c.get(l) + 1
                        c.update({l:c.get(l) + 1})

read_file()
print("Dictionary", c)

def find_greatest_distance():
    # Loop through other method 
    # def find_distance_to_next(curr, next):
    # just define next as looping through entire array 
    # would a map not be better here then 
    return 0


# read file, add count to a map 