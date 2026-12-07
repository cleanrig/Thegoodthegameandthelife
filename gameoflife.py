import random
import turtle
import time

def draw(grid, cell_size):
    turtle.tracer(False)
    for list in grid:
        for cell in list:
            if cell == 1:
                turtle.begin_fill()
            side = 0
            turtle.right(90)
            while side < 4:
                turtle.forward(cell_size)
                turtle.left(90)
                side += 1
            if cell == 1:
                turtle.end_fill()
            turtle.left(90)
            turtle.forward(cell_size)
        turtle.left(180)
        turtle.forward(cell_size*len(grid))
        turtle.left(90)
        turtle.forward(cell_size)
        turtle.left(90)
    turtle.left(90)
    turtle.forward(cell_size*len(grid))
    turtle.right(90)
    turtle.tracer(True)


# this function takes a length and a percent then returns a list with that length and that percent of cells alive
def list_part(length, perc_alive):

    # length is the length of of list that will be returned
    # length should be an integer
    # perc_alive is the percentage of the cells that should be alive
    # perc_alive is a float between 0.0 and 1.0
    # remember perc_alive is roughly how many will be alive, and will get more accurate the longer the list

    # this variable is a 1d list that holds all the cells, and the list will be returned at the end
    list_ret = []

    # this variable is an int that keeps track of where in the list rhe while statement is at
    pos = 0

    # this while statement loops through every cell in the list and the code inside it sets the state of the cell
    while pos < length:

        # this if statement checks if a random float is less then the alive percent
        if perc_alive < random.random():

            # if the above random float is greate then perc_alive it will make sure the cell is dead
            list_ret.append(0)

        # this else statement sets the cell value if the perc_alive is bigger then the random number
        else:

            #this line sets the cell to alive
            list_ret.append(1)

        # this one increments the position variable so that we don't wait forever
        pos += 1

    # this line returns the list when the while statement is done
    return list_ret
    # -.. --- -. .----. - / -- .- -.- . / .- / .--- --- -.- . / .- -... --- ..- - / - .... .. ... / .-.. .. -. .




# get_matrix retuns a 2d list of 1's and 0's
def get_list(dimension, per_alive=None):
    """get_list returns a 2d list of 1's and 0's.\nThe amount of 1's can be controlled by changing the second input.

    The fist input of this function controls the size of grid.
    And the second input of get_list controls the amount of alive cells in the list"""

    # dimension defines the amount of cells on one side of the list,
    # and should be an int.
    # per_alive is what percentage of the cells are alive,
    # and should be a float between 0.0 and 1.0,
    # and is optional.

    # this if statement checks if a percentage was passed into the function and if not randomly sets it
    if per_alive is None or per_alive > 1.0:
        per_alive = random.random()

    # this if statemnt checks if the size was passed and errors if not returns an error
    if dimension is None:
        return -1

    # if I need to explain this to you, you are amish and shouldn't be reading this anyway
    if dimension == 0:
        return -2

    # this line declares the 2d list that will be returned by this function
    list_final = []

    # this variable keeps track of what 1d list we are at in the 2d list
    i = 0

    # this while statement runs until we append every 1d line into the final list
    while i < dimension:

        # line 86 of 1 krillon trillion appends a 1d list to the 2d list
        list_final.append(list_part(dimension, per_alive))

        # I bet you'll never figure out that this next line increments the variable i so we don't wait forever
        i += 1

    return list_final

def get_three(line, pos):
    if pos == 0:
        return line[pos] + line[pos+1]
    if pos == len(line) - 1:
        return line[pos] + line[pos-1]
    return line[pos-1] + line[pos] + line[pos+1]

def get_surrond(posi, center, top, bot):
    return get_three(top, posi) + get_three(bot, posi) + (get_three(center, posi)-center[posi])
    

def is_alive(grid, pos, diesbel, diesabo):
    empty_line = [0 for _ in range(len(grid))]
    if pos[0] <= 0:
        topl = empty_line
    else:
        topl = grid[pos[0]-1]
    if pos[0]+1 >= len(grid):
        botl = empty_line
    else:
        botl = grid[pos[0]+1]
    sumc = get_surrond(pos[1], grid[pos[0]], topl, botl)
    return not (sumc <= diesbel or sumc >= diesabo)
    

def update(grid_cur, under, over):
    ret_grid = []
    temp = []
    line_pos = 0
    cel_pos = 0
    while line_pos < len(grid_cur):
        while cel_pos < len(grid_cur):
            temp.append(is_alive(grid_cur, (line_pos, cel_pos), under, over))
            cel_pos += 1
        line_pos += 1
        cel_pos = 0
        ret_grid.append(temp)
        temp = []
        
    return ret_grid

turtle.turtles()

turtle.pencolor("pink")

turtle.penup()

turtle.left(180)

turtle.forward(100)

turtle.right(90)

turtle.forward(100)

turtle.right(90)

turtle.pendown()

dimension = 10

alive_maybe = 0.3

ppc = 10

gens = 30

dies_below = 2

dies_above = 5

delay = 1

grid_cur = get_list(dimension, alive_maybe)

draw(grid_cur, ppc)

cur_gens = 1

while cur_gens < gens:
    turtle.clear()
    grid_cur = update(grid_cur, dies_below, dies_above)
    draw(grid_cur, ppc)
    time.sleep(delay)
    # if I know anything about math, which I dont, this should work.
    

turtle.left(90)

draw(update(grid_cur, dies_below, dies_above), ppc)

turtle.done()

turtle.bye()

# I took a calculated risk but bad am I bad at math
