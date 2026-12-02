




from add import add_product
from admin_pannel import user_pass
from show import show
from remove import remove
def main():
    while True:
        login=input("1.admin 2.user 3.exit=")
        match login:
            case "1":
                username=input("enter your username=").strip().lower()
                password=input("enter your password=").strip()

                if user_pass(user=username,login_password=password)=="login admin":
                    while True:
                        command=input("1.add 2.show 3.remove 4.exit=")

                        match command:
                            case "1":
                                product_ID=int(input("enter product ID="))

                                name=input("enter product_name=")

                                category=input("1.winter coat 2.formal clothes 3.sport clothes 4.accessory 5.shoes=")

                                match category:
                                    case "1":
                                        category="winter coat"
                                        kind="none"
                                    case "2":
                                        category="formal clothes"
                                        kind=input("'1.suit and skirt 2.suit and pants=")   
                                        match kind:
                                            case "1":
                                                kind="suit and skirt"
                                            case "2":
                                                kind="suit and pants"    
                                    case "3":
                                        category="sport clothes"
                                        kind="none"
                                    case "4":
                                        category="accessory"
                                        kind="none"
                                    case "5":
                                        category="shoes"  
                                        kind=input("1.formal 2.sport=") 

                                gender=input("1.male 2.female")
                                match gender:
                                    case "1":
                                        gender="male"
                                    case "2":
                                        gender="female"    

                                stock_quantity=int(input("enter the stock_quantity="))

                                price=int(input("enter the price="))
                                add_product(ID=product_ID,namee=name,categoryy=category,kindd=kind,genderr=gender,pricee=price,stock_quantityy=stock_quantity) 
                            case "2":
                                show()
                            case "3":
                                product_ID=int(input("enter the product_ID ="))
                                remove(ID=product_ID)














main()                    

                                  
                                        
                                        









                    



 