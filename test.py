from fastapi import FastAPI
from pydantic import BaseModel



app = FastAPI()


user_db = {
    1:{"name":"sudhanshu", "age": 30},
    2:{"name": "amrendra", "age": 25},
    3:{"name":"mustafa", "age": 28}
}



class User(BaseModel):  # To validate the data, name & age is validated here by "user" class
    name:str
    age:int


@app.put("/user_db/data/v1/update/{user_id}")   # We are using put method bcz we create this function to update the user, then trying to create the route
def user_update(user_id:int,user:User):         # we need to parametrize the {user_id}, because we are using Put function.
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated successfully", "user": user_db[user_id]}
    
    else:
        return {"message": "User not found"}
    
# After run this code & change inside the swagger ui, we can easily get the update in terminal section
# To check it inside the postman select "PUT" option, give the url "http://localhost:8000/user_db/data/v1/update/2"
# we get the change inside postman & terminal output as we update user_id=2 



@app.delete("/user_db/data/v1/delete/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]  # if user_id in user_db, then it will do the delete operation
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
    
    
# For ui swagger we can do it by " http://127.0.0.1:8000/docs",
# Inside the postman, we just have to select "DELETE" option, then set the url "http://localhost:8000/user_db/data/v1/delete/3"
# keep the "none" option.
# we will get the result as  "detail": "Method Not Allowed"