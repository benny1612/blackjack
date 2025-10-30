def ask_player_action() -> str:
    
    flag=True
    while flag:
        user_input=input("enter S or H:")
        match user_input:
            case "S":
                flag=False
                return ("S")
            case "H":
                    flag= False
                    return('H')
          
                
         
   
           
    
    
        
ask_player_action()