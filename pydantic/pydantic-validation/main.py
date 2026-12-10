from pydantic import BaseModel, EmailStr

class POCModel:
    id : int
    name : str
    age : int
    email : EmailStr