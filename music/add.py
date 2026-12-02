



music={}
def addd(ID:int,titlee:str,singerr:str,stylee:str):
    """add to playlist

    Args:
        ID (int): ID number
        titlee (str): title of the song
        singerr (str): singer of the song
        stylee (str):style of the song
    """
    global music

    if ID not in music:
        music[ID]={"title":titlee,"singer":singerr,"style":stylee}
        print(music)
            
    else:
        print("wrong ID")
