email = input("enter an email address:- ").strip()

if "@" in email and "." in email.split("@")[-1]:            #it only checks the format not whether domain is something meaningful or real 
    username, domain = email.split("@")
    print(f"\nusername:- {username}")
    print(f"domain:-   {domain}")
else:
    print("invalid email format!!! ")
