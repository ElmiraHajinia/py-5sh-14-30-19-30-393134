



from add import music
def nextt(ID:int):

    id_list=list(music.Keys())
    if ID in id_list:
        current_index=id_list.index(ID)
        if current_index==len(id_list)-1:
            print("last music")
            return
        else:
            current_index=current_index+1
            next_ID=id_list[current_index]
            print(music[next_ID])

    else:
        print("wrong ID") 
        return   
        

    

        
   