



from add import music
def deleteee(ID:int):
    if ID in music:
        music.pop(ID)
        print(music) 
            
    else:
        print("wrong ID")       

    