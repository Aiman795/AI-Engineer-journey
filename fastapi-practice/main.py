from fastapi import FastAPI,Query
from typing import Annotated


app=FastAPI()

@app.get("/")
def home():
    return {"message": "hello world"}

@app.get("/about")
def about():
    return "my name is aiman . i am software enineer"

@app.get("/items/{item_id}")
def get_items(item_id:int):
    return {"item":item_id}

@app.get("/search")
def search_n(q: str,skip: int=0, limit: int=10):
    return {"q":q,"skip":skip,"limit":limit}

@app.get("/search")
def search_n(q: Annotated[str | None, Query(max_length=50)] = None, skip: Annotated[int, Query(ge=0)] = 0, limit: Annotated[int, Query(ge=0, le=100)] = 10,):
    return {"q":q,"skip":skip,"limit":limit}

@app.get("/users/{user_id}/posts")
def search_user(user_id:int,skip: Annotated[int, Query(ge=0)] = 0, limit: Annotated[int, Query(ge=1, le=100)] = 10,):
    return {"user id":user_id,"skip":skip,"limit":limit}

@app.get("/users/me")
def read_current_user():
    return {"user_id": "the current user"}

# 2. Dynamic route comes second
@app.get("/users/{user_id}")
def search_user(user_id: int):
    return {"user_id": user_id}