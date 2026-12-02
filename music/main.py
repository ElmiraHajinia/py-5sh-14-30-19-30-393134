



from add import addd
from show import show
from delete import deleteee
from edit import editt
from search import search
from next import nextt
from previous import previouss
while True:
    command=input("1.music managment 2.music player 3.exit=").strip()
    match command:
        case "1":
            menu=input("1.add 2. show 3.delete 4.edit 5.search 6.exit=").strip()
            match menu:
                case "1":
                    while True:
                        music_ID=int(input("enter music_ID="))
                        title=input("enter title=")
                        singer=input("enter singer=")
                        style=input("enter style=")
            
                        addd(ID=music_ID,titlee=title,singerr=singer,stylee=style)
                        break
                case "2":
                    show()    
                case "3":
                    music_ID=int(input("enter ID="))
                    deleteee(ID=music_ID)
                case "4":
                    editt(ID=music_ID)
                case "5":
                    music_ID=int(input("enter ID="))   
                    search(ID=music_ID)
                case "6":
                    break

        case "2": 
            while True: 
                menu=input("1.next 2.previous 3.back to main menu=")  
                match menu:
                    case "1":
                        music_ID=int(input("enter music_ID="))
                        nextt(ID=music_ID)
                    case "2":  
                        music_ID=int(input("enter music_ID="))  
                        previouss(ID=music_ID)
                    case "3":
                        break    
                        


