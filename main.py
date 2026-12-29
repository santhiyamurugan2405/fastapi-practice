from fastapi import FastAPI
# from fastapi import Depends

app=FastAPI()
@app.get("/")
def home():
    return{
        "message":"Welcome to FastAPI"
    }

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     return{
#         "user_id":user_id,
#         "name":"Santhiya"
#     }

# def get_name():
#     return "Real User"

# @app.get("/profile")
# def get_profile(name:str=Depends(get_name)):
#     return{
#         "name":name
#     }