
game_running = True


while game_running:

    command = input("which direction would you like to go?(north, east, )")
    
    if command == "east":
        print("you are at the river!")
        while True:
            command = input("you have two choices, go back to the forest, or swim(swim, forest)")
            if command == "forest":
                    print("You are back in the forest")
                    break
            elif command == "swim":
                    print("Game is over, you lose")
                    game_running = False
                    break 
                    
            
                 
        
    elif command == "north":
          print("you walk into a cave, find treasure and win!")
          break
    




