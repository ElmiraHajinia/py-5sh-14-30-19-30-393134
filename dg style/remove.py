



from add import data,data_dict

def remove(ID:int):
    if ID in data_dict:
        deleted=data_dict.pop(ID)
        print(deleted)
        print("*"*30)
        print(data)
    else:
        print("wrong ID")    
         