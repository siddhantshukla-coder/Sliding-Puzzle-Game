#importing important modules
import time
import turtle as t
import random as r
import json
import os

moves_count=0
begin_time=0
level = 1  #  new variable for levels

file=open("All the plays stored","w")


# providing my code output some speed 

screen=t.Screen()
screen.tracer(0)
screen.update()

# defining an empty list(2-D)
grid_value=[]
final=[]

# this turtle object is supposed to overwrite numbers on the square grid
writer= t.Turtle()
writer.hideturtle()
 #this turtle records time.
times=t.Turtle()
times.hideturtle()
times.penup()
times.goto(200, 200)

#  new turtle to display level
level_writer = t.Turtle()
level_writer.hideturtle()
level_writer.penup()
level_writer.goto(-200, 200)

username = t.textinput("Input Box", "Enter your name here : ")

# defining necessary functions
LEADERBOARD_FILE = "leaderboard.json"
def load_leaderboard():    #initially this will return an empty list, and then further keep returning the last with the dictionaries which will be added to it as more people will play the game.
    if os.path.exists(LEADERBOARD_FILE):  #checks if the file is present, else creates it in the given folder.
        with open(LEADERBOARD_FILE,"r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:   #but if there is an error, it returns an empty list.
                return []
    return[]
def save_leaderboard(data): #data will be given in the form of dictionaries.
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(data, f, indent=4)       # f is the same file which we have opened

def update_leaderboard(username, score, moves, time_taken):
    data= load_leaderboard() # we call our function to return all the data present in this, as a list.
    data.append({
        "username" : username,
        "score" : score,
        "moves" : moves,
        "time_taken" : time_taken


    })
    save_leaderboard(data)
    return data
def display_leaderboard():
    
    leaderboard_data = load_leaderboard()
    leaderboard_data.sort(key=lambda x: x["score"])  # lambda is an inbuilt function which extracts only the score key of all the dictionaries stored in data is a list.
    top3 = leaderboard_data[:3]  # show only top 3

    lb_turtle = t.Turtle()
    lb_turtle.hideturtle()
    lb_turtle.penup()
    lb_turtle.goto(0, -330)
    lb_turtle.pendown()
    lb_turtle.write(" LEADERBOARD ", align="center", font=("Arial", 18, "bold"))

    y_COORDINATE = -360
    i = 0  # manual counter
    for entry in top3:
        lb_turtle.penup()
        lb_turtle.goto(0, y_COORDINATE - i * 25)
        lb_turtle.pendown()
        lb_turtle.write(
            f"{i+1}. {entry['username']} - Score: {entry['score']} , Moves: {entry['moves']} , Time: {entry['time']}",
            align="center",
            font=("Arial", 14, "normal")
        )
        i += 1
def update_timer():
    time_moved=int(time.time()-begin_time)
    min=time_moved//60
    sec=time_moved%60
    times.clear()
    times.write(
        f"Time: {min:02d}:{sec:02d}",
        align="center",
        font=("Arial", 16, "normal")
    )
    screen.update()
    screen.ontimer(update_timer, 1000)


#   solvability check for 4x4 grid
def is_solvable(numbers):
    flat = [n for n in numbers if n != ""]
    inversions = 0
    for i in range(len(flat)):
        for j in range(i + 1, len(flat)):
            if flat[i] > flat[j]:
                inversions += 1
    blank_index = numbers.index("")
    blank_row_from_bottom = 4 - (blank_index // 4)
    #  correct grid rule
    if blank_row_from_bottom % 2 == 0:
        return inversions % 2 != 0
    else:
        return inversions % 2 == 0






# creates a grid of random numbers, and implants it into grid (2-D) and then providing appropriate co-ordinates.
# also checks inversions through recursions
def create_grid():
    global begin_time
    grid_value.clear()
    numbers= r.sample(range(1,16),15)
    numbers.append("")
    
    # level-based shuffle intensity
    for _ in range(level * 5):
        r.shuffle(numbers[:-1])
    numbers[-1]=""                # making blank only in the bottom right position.
    
        
    check_inversion(numbers)
    
    begin_time=time.time()
    update_timer()

    #  show current level
    level_writer.clear()
    level_writer.write(f"Level: {level}", align="center", font=("Arial", 16, "bold"))


# for a 4 times 4 grid(even), if number of inversions are even, then the number pattern is solvable.
def check_inversion(n):
    if not is_solvable(n):
        rm = r.sample(range(1,16),15)
        rm.append("")
        # always overwrite grid_value
        grid_value.clear()
        for i in range(0, 16, 4):
            row = rm[i:i+4]
            grid_value.append(row)
        check_inversion(rm)
    else:
        # if solvable, make sure grid_value has 4 rows
        grid_value.clear()
        for i in range(0, 16, 4):
            row = n[i:i+4]
            grid_value.append(row)


    
# this function is for swapping the number which is tapped.
def swap_on_tap(i,j):
    
    if i < 3 and grid_value[i+1][j] == "":
        temp=grid_value[i][j]
        grid_value[i][j]=grid_value[i+1][j]
        grid_value[i+1][j]=temp
        with open(LEADERBOARD_FILE,"w") as f:
            json.dump("Blank right",f)
        return True
    elif i > 0 and grid_value[i-1][j] == "":
        temp=grid_value[i][j]
        grid_value[i][j]=grid_value[i-1][j]
        grid_value[i-1][j]=temp
        with open(LEADERBOARD_FILE,"w") as f:
            json.dump("Blank left",f)
        return True
    elif j < 3 and grid_value[i][j+1] == "":
        temp=grid_value[i][j]
        grid_value[i][j]=grid_value[i][j+1]
        grid_value[i][j+1]=temp
        with open(LEADERBOARD_FILE,"w") as f:
            json.dump("Blank up",f)
        return True
    elif j > 0 and grid_value[i][j-1] == "":
        temp=grid_value[i][j]
        grid_value[i][j]=grid_value[i][j-1]
        grid_value[i][j-1]=temp
        with open(LEADERBOARD_FILE,"w") as f:
            json.dump("Blank down",f)
        return True
    else:
       
        return False
    

# this function redraws grid, after updating values on 2 - D grid.
def redraw_grid():
    
    writer.clear()
    for i in range(4):
        for j in range(4):
            value_required = grid_value[i][j]
            x = -100 + j * 50 + 20
            y = 100 - i * 50 + 5
            writer.penup()
            writer.goto(x, y)
            writer.pendown()
            writer.write(str(value_required), align="center", font=("Arial", 20, "bold"))


def check_completion():
    global min
    global sec
    global writer
    global moves_count
    global grid_value
    final=[[1, 2, 3 ,4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, ""]]
    if grid_value==final:
        elapsed = int(time.time() - begin_time)
        min, sec = divmod(elapsed, 60)

        writer.penup()
        writer.goto(0,-300)
        writer.pendown()
        writer.write("Done!", align="center", font=("Courier", 30, "bold"))
        writer.penup()
        writer.goto(0, -230)
        writer.pendown()
        writer.write(f"Moves: {moves_count}", align="center", font=("Arial", 20, "normal"))
        writer.penup()
        writer.goto(0,-265)
        writer.pendown()
        writer.write(
            f"Time: {min:02d}:{sec:02d}",
            align="center",
            font=("Arial", 20, "normal"))
        screen.update()
        
        score = (moves_count + min*60 + sec)/2
        

        

        update_leaderboard(username, score, moves_count, elapsed)
        display_leaderboard()
    else:
        pass
    

# this takes in input from turtle.on click and passes the rows columns in the swap_on_tap function.
def click_handler(x, y):
    global moves_count
    j = int((x+100)//50)
    i = int((150-y)//50) # this is because the initial coordinates of the centre of grid is 0,50
    if 0 <= i < 4 and 0 <= j < 4:
        if swap_on_tap(i, j):  # Only count if a move happened
            moves_count += 1
            redraw_grid()
            check_completion()


# askING level before starting
def choose_level():
    global level
    choice = screen.textinput("Select Level", "Choose difficulty:\n1 - Easy\n2 - Medium\n3 - Hard") # pop menu
    try:
        level = int(choice)
        if level not in [1, 2, 3]:
            level = 1
    except:
        level = 1

CHECKPOINT_FILE = "checkpoint.json"
def save_checkpoint():
    
    checkpoint_data = {
        "grid_value": grid_value,
        "moves_count": moves_count,
        "begin_time": begin_time,
        "level": level,
        "username": username
    }
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump(checkpoint_data, f, indent=4)
def load_checkpoint():
    # ths function hrelps to load the game from out checkpoint
    global grid_value, moves_count, begin_time, level, username
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r") as f:    # similar error handling as in leaderboard.
            try:
                checkpoint_data = json.load(f)
                grid_value = checkpoint_data["grid_value"]
                moves_count = checkpoint_data["moves_count"]
                begin_time = checkpoint_data["begin_time"]
                level = checkpoint_data["level"]
                username = checkpoint_data["username"]
                return True
            except json.JSONDecodeError:
                return False
    return False
    
def stopResume_game(x, y):
    if (x < 310 and x > 290) and (y < 310 and y > 290):
        save_checkpoint()
        print("Game paused and saved!")





# now we begin with the main function.
# either load the game as normal or continue from the checkpoint.
if not load_checkpoint():
    choose_level()
    create_grid()
else:
    update_timer()  # restart timer from saved begin_time
    redraw_grid()
    level_writer.clear()
    level_writer.write(f"Level: {level}", align="center", font=("Arial", 16, "bold"))



t.hideturtle()

rows, cols=4,4

origin_x = -100  # left edge
origin_y = 100   # top edge

#drawing 4 times 4 grid and filling colours
for k in range(4):
    t.speed(0)
    for j in range(4):
        t.speed(0)
        x = origin_x + j * 50
        y = origin_y - k * 50

        t.penup()
        t.goto(x, y)
        t.pendown()

        t.begin_fill()
        for i in range(4):
            t.forward(50)
            t.left(90)
            if (j%2==0 and k%2==0):
                t.fillcolor("#ADD8E6")
            if (j%2!=0 and k%2==0):
                color="green"
                t.fillcolor(color)
            if (j%2!=0 and k%2!=0):
                t.fillcolor("#ADD8E6")
            if (k%2!=0 and j%2==0):
                color="green"
                t.fillcolor(color)
        
        t.end_fill() 
        t.penup()
        t.forward(50)
        t.pendown()
    
    t.penup()
    t.right(90)
    t.forward(50)
    t.left(90)
    t.pendown()
# over writing numbers over square grid.
for i in range(4):
    for j in range(4):
        writer.speed(0)
        value_required = grid_value[i][j]
        x = -100 + j * 50 + 20
        y = 100 - i * 50 + 5
        writer.goto(x, y)
        writer.write(str(value_required), align="center", font=("Arial", 20, "bold"))  
        
#now we need the done option after completing the game solve.

screen.onclick(click_handler)

t.done()
