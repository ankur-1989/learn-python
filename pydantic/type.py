from typing import NewType, TypedDict
import random

type User = dict[str, str|int|None]

RGB = NewType("RGB", tuple[int, int, int])

class User(TypedDict):
    first_name: str
    last_name: str
    email: str
    age: int
    fav_color: RGB | None 
    
def random_choice[T](items: list[T]) -> T:
    return random.choice(items)    
    
user = random_choice([user1, user2])    