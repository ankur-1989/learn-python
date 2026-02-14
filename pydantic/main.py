from pydantic import validate_call

@validate_call
def create_user(first_name: str, last_name: str, age: int) -> dict:
    email = f"{first_name.lower()}_{last_name.lower()}@example.com"
    
    
    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "age": age
    }
 
user: dict = create_user("ankur", "gupta", 37)
## we can use mypy to show errors to type check but still wont prevent us to run the code.
## if we want to stop us to proceed we would need data validation
user1 = create_user("ankur", "gupta", "39") ## Not enforcing any type validation only type hinting what should be the type
print(user)    
print(user1)