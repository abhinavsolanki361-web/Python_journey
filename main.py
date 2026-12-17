# Python Practical Assignment: User Registration & Login System
# Create a complete User Registration and Login System using Python.
# 1. Create a User Dataclass
# Use @dataclass to create a User class with the following attributes:
# Name (str)
# Age (int)
# Weight (float)
# Email (str)
# Phone (str)
# Username (str)
# Password (str)
# City (str)
# 2. Registration Function
# Create a decorator called @regcheck and apply it to the registration function.
# python
# Plain Text
# @regcheck def registration(user: User):     # Validate user details     # Check duplicate username and email     # Save user data into users.json     pass 
# 3. Login Function
# Create another decorator called @loginCheck and apply it to the login function.
# python
# Plain Text
# @loginCheck def login(username, password):     # Verify username and password     # Check user credentials from users.json     # Allow maximum 3 failed attempts     pass 
# 4. Additional Requirements
# Store user information in a JSON file.
# Use dataclasses.asdict() to convert objects into dictionaries.
# Validate all user details before registration.
# Prevent duplicate usernames and email addresses.
# Display registration and login execution time.
# Use decorators to handle validation and authentication.
# Use exception handling wherever required.
# Store passwords securely using password hashing.
# 5. Bonus Tasks
# Create a logout function.
# Create a change password function.
# Create an update profile function.
# Create an admin function to display all registered users.
#  Objective: Practice Dataclasses, Decorators, JSON File Handling, Functions, Exception Handling, Password Validation, and Execution Time Measurement by building a real-world Python project.





from dataclasses import dataclass,asdict
import json
import hashlib
import secrets
import functools
import time




failed_attempts = 0

@dataclass
class User:
    name:str
    age:int
    weight:float
    email:str
    phone:str
    username:str
    password:str
    city:str

user_object=User(name="Abhinav",age=19,weight=65.400,email="abhinavsolanki360@gmail.com",phone="9760402062",username="Abhinav1230",password="abhinav@000",city="Kasganj")



def load_user():
    try:

        with open("users.json","r") as file:
            data=json.load(file)
            return data
        
    except FileNotFoundError:
        return[]
    

def save_user(users):

    with open("users.json","w") as file:
        json.dump(users,file,indent=4)

def password_hashing(user):

    salt=secrets.token_bytes(16)
    salt_hex=salt.hex()
    password_bytes=user.password.encode()

    hashed_password=hashlib.pbkdf2_hmac(
    "sha256",
     password_bytes,
     salt,
     600000
             )

    hashed_password_hex=hashed_password.hex()

    return {"salt":salt_hex,
           "password_hash":hashed_password_hex
            }



def regcheck(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        print("Function starting...")
        starting_time=time.perf_counter()
        result=func(*args,**kwargs)
        print("Function ending..")
        ending_time=time.perf_counter()
        total_time=ending_time-starting_time
        print(f"Total execution time:{total_time}")
        return result
    return wrapper



@regcheck
def registration(user:User):

    result=user_validation(user)
    if result != "registration successful!":
        return result
    
    try:

    
        data=load_user()

        for check in data:
            if user.username==check["username"]:
                return "Registration rejected! Username already exists."

            if user.email==check["email"]:
                return "Duplicate email found!"

        user_data = asdict(user)

        hash_result=password_hashing(user)
        user_data["password"]=hash_result["password_hash"]
        user_data["salt"] = hash_result["salt"]

        data.append(user_data)

        save_user(data)
        return "registration successful...."
    except Exception as e:
        print(e)
        return "Registration failed!"


def retry(times=3,delay=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args,**kwargs):

                for attempt in range(1,times+1):
                    try:
                        result=func(*args,**kwargs)
                        if result == "Login successful!":
                            return result
                        elif result=="Account temporarily locked!":
                            return result

                        elif result =="username not found!":
                            return result
                        else:
                            print("login failed!")
                            if attempt < times:
                                time.sleep(delay)
                    
                    except Exception as e:
                        print(f"Attempt:{attempt} failed:{e}")

                        if attempt < times:
                            time.sleep(delay)
                        else:
                            return "Login failed due to an error!"

                return "Login failed after maximum attempts!"
                                      
        return wrapper
    return decorator




def loginCheck(func):
    @functools.wraps(func)
    
    def wrapper(*args,**kwargs):
        print("Function starting...")
        starting_time=time.perf_counter()
        result=func(*args,**kwargs)
        print("Function ending..")
        ending_time=time.perf_counter()
        total_time=ending_time-starting_time
        print(f"Total execution time:{total_time}")
        return result

    return wrapper



@retry(times=3, delay=3)
@loginCheck
def login(username,password):

    global failed_attempts

    if failed_attempts >=3:
        return "Account temporarily locked!"
    try: 
        load=load_user()

        for data in load:
            if data["username"] == username:
                matched_user=data
                break
        else:
            return "username not found!"

    
        salt=matched_user["salt"]
        salt_byte=bytes.fromhex(salt)
        password_byte=password.encode()
        password_hash=hashlib.pbkdf2_hmac("sha256",password_byte,salt_byte,600000)
        hash=matched_user["password"]

        password_hass_hex=password_hash.hex()
        if password_hass_hex==hash:
            failed_attempts = 0
            return "Login successful!"
        else:
        
                failed_attempts += 1

                if failed_attempts >= 3:
                    return "Account temporarily locked!"

                return f"Incorrect password! Attempts left: {3 - failed_attempts}"
    except Exception as e:
        print(e)
        return "Login failed due to an error!"
        

def user_validation(user):

    if not isinstance(user.name,str):
        return "Name must be a String!"
    if not user.name.strip():
        return "Name cannot be empty!"      

    if type(user.age) !=int:
        return "Age must be Integer!"

    if not user.age >=18:
        return "Age must be grater than 18 or above!" 

    if type(user.weight) !=float:
        return "Weight must be a Float!"

    if  user.weight <=0:
        return "Weight must be Positive!"

    if type(user.email) !=str:
        return "Email must be a String!"

    if not "@" in user.email:
        return "@ must in Email!"

    if not user.email.endswith((".com",".in")):
        return "Email must ends with .com or .in !"

    if " " in user.email:
        return "Space does not allowed in Email!"

    email_parts = user.email.split("@")

    if not email_parts[0]:
        return "Text before @ is required!"

    if not email_parts[1]:
        return "Text after @ is required!"


    if type(user.phone) !=str:
        return "Phone Number must be String!"

    if not len(user.phone) == 10:
        return "Phone number's lenght must be 10.."

    if not user.phone.isdigit():
        return "phone Number must be in digit!"

    if type(user.username) !=str:
        return "Username must be String!"

    if not user.username.strip():
        return "Username can not be empty!"

    if " " in user.username:
        return "Sapce dose not allowed in Username!"

    if not len(user.username)>=4 or not len(user.username)<=12:
        return "Username must be Grater than 4 or less than 12 !"

    if type(user.password) != str:
        return "Password must be String!"

    if len(user.password) < 8:
            return "Password must be minimum 8 characters!"

    if " " in user.password:
            return "Sapce dose not allowed in Password!"

    if not user.password.strip():
        return "Password can not be empty!"


    if type(user.city) != str:
            return "City must be String!"
    
    if any(char.isdigit() for char in user.city):
        return "City must not contain numbers!"
    
    if not user.city.strip():
        return "city can not be empty!"


    return "registration successful!"


# # Registration test
# result = registration(user_object)
# print(result)

# # # Login test
result = login("Abhinav1230", "abhinav@000")
print(result)



    
    


    





    

    

    
    
    

    

    


    

    


    