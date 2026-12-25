a = []
b = ['r', 'o', 'y', 'g', 'b', 'v']
example1 = 'obbvb'
example2 = 'roygbv'
example3 = 'vbgyor'
example4 = 'vvvvvv'
# total_distance = 0
# read file 

def read_file():
    # with open("../day2input.txt", encoding="utf-8") as f:
    with open("day2input_modified.txt", encoding="utf-8") as f:
        for line in f:
            # iterate through length of line and add to an array 
            for l in line:
                # We know that the value is one of r o y g b v 
                if(l in b):
                    a.append(l)

def find_distance_to_next(curr, next):
    #we take the current index and then the one supplied 
    #
    curr_index = b.index(curr)
    next_index = b.index(next)
    # do we even need to loop
    
    if(curr_index == next_index): 
        return len(b) 
    
    if(curr_index < next_index):
        return next_index - curr_index

    if(next_index < curr_index):
        # distance is then from current index to the end + next index 
        return (len(b) - curr_index) + next_index
    

read_file()


def calculate(input):
    total_distance = 0
    # say we have distance 
    start_location = 'r'

    # test = find_distance_to_next(curr= current_location, next= next_location)

    # so we loop through getting the total distance as well
    first_run = True
    prev_location = ''
    # for i in range (len(a)):
    for i in range (len(input)):
        # a is the sequence so the waypoint to which to go to 
        # b is the array being traversed 
        # curr is the start and next is from the input
        
        # conditonals
        if(first_run):
            total_distance += find_distance_to_next(curr=start_location, next=input[i])
            print("Going from ", start_location, " Going to ", input[i], " Distance of : ", total_distance)
            prev_location = input[i]
            first_run = False
            continue

        total_distance += find_distance_to_next(curr=prev_location, next=input[i])
        print("Going from ", prev_location, " Going to ", input[i], " Distance of : ", total_distance)
        prev_location = input[i]
    return total_distance




print(calculate(example1))
print(calculate(example2))
print(calculate(example3))
print(calculate(a))


    

    