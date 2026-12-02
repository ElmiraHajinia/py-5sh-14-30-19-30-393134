



from add import music
def previouss(ID:int):

    id_list=list(music.Keys())
    if ID in id_list:
        current_index=id_list.index(ID)
        if current_index==0:
            print("first music")
            return
        else:
            current_index=current_index-1
            previous_ID=id_list[current_index]
            print(music[previous_ID])

    else:
        print("wrong ID") 
        return   