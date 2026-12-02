




from add import music
def editt(ID:int):
    

    while True:
        if ID in music:
            edit=input("1.title 2.singer 3.style 4.exit")
            match edit:
                case "1":
                    titlee=input("enter new title=")
                    music[ID]["title"]=titlee
                case "2":
                    singerr=input("enter new singer=")
                    music[ID]["singer"]=singerr
                case "3":
                    stylee=input("enter new style=")
                    music[ID]["style"]=stylee  
                case "4":
                    print(music)
                    break    

                     
        else:
            print("wrong ID number")      
        print(music)       



