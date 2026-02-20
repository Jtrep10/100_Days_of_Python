"""
def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
while(not wall_on_right()):
    if(front_is_clear()):
        move()
    else:
        turn_left()
        
while(not at_goal()):
    if(not wall_on_right()):
        turn_right()
        move()
    elif(front_is_clear()):
        move()
    else:
        turn_left()
        
https://reeborg.ca/index_en.html         
       
        
"""