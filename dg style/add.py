



data=[]
data_dict={}
def add_product(ID:int,namee:str,categoryy:str,kindd:str,genderr:str, pricee:int,stock_quantityy:int)->list[dict]:
    data_dict[ID]={"product_name":namee,"category":categoryy,"kind":kindd,"gender":genderr,"stock_quantity":stock_quantityy,"price":pricee}
    print("*"*30)
    data.append(data_dict)
    print(data)
    print("*"*30)
