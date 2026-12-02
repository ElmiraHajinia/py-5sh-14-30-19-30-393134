




list_pass=["12345678","12345678f"]
list_user=["admin","admin123"]
def user_pass(user:str,login_password:str):
    while True:
        if user.isspace()!=True and user.isascii()==True:
            if login_password.isalnum()==True and login_password.isspace()!=True:
                if user in list_user and login_password in list_pass:
                    return("login admin") 
        else:
            continue