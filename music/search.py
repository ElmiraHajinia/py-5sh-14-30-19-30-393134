



from add import music
def search(ID:int):
    
    while True:
        if ID in music:
            print(music[ID])
            break
        else:
            print("wrong ID")    
