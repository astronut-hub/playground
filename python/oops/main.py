import json
# dict = json.load(json_file) json_file -> dict
# dict = json.loads(json) json -> dict
# json_file = json.dump(dict) dict -> json_file
# json = json.dumps(dict) dict -> json


# Example of a global descriptor that can be used in multiple classes requiring age in the model or parameter , otherwise if we would have defined inside a specific class using @property we would have to do it every time in all the classes that are gonna use age
class AgeNumber:
    def __set_name__(self, owner, name):
        self.age = f"_{name}"


    def __set__(self, instance, value):
        
        if value < 0:
            raise ValueError("Age cannot be negative")
        else:
            setattr(instance,self.age,value)

    def __get__(self, instance, owner):
        
        if instance is None:
            return self
        
        return getattr(instance,self.age)


class User:

    age = AgeNumber()
    
    def __init__(self, name:str, email:str, age:int, gender:str):
        """
        1. self.name -> supposed to be publicly accessed.

        2. self._name -> implementation detail (should be treated as protected but can be accessed)

        3. self.__name -> should be treated as private but can be accessed via name mangling print(_User__name)

        """

        self.name = name
        self.email = email
        self.age = age
        self.gender = gender


    #getter
    @property
    def name(self) -> str:
        return self._name

    #setter
    @name.setter
    def name(self,name:str) -> None:
        self._name = name


    """
    1. instancemethod -> normal functions or memeber methods we define in a class , accepts self in parameter.

    2. @classmethod are class specific methods that can be called without object instantiation -> most common use case alternative constructors or functions , check example below, accepts cls in parameter.

    3. @staticmethod are methods that can be used without object instantiations similar to classmethod but are used for utility related purposes respective to a class, doesn't accept any self or cls parameter just defined as regular function.
    """

    @classmethod
    def create_user_csv(cls, row:str) -> User:
        data : list = row.split(",")
        return cls(*data)

    @classmethod
    def create_user_dict(cls, data:dict) -> User:
        return cls(**data)


    @staticmethod
    def verify_user_data(data : dict) -> bool:

        if not User.verify_email(data["email"]):
            return False

        elif not User.verify_age(data["age"]):
            return False

        elif not User.verify_gender(data["gender"]):
            return False

        else:
            return True


    @staticmethod
    def verify_email(email:str) -> bool:
        return "@" in email

    @staticmethod
    def verify_gender(gender:str) -> bool:
        return gender == "Male" or gender == "Female" or gender == "Other"

    @staticmethod
    def verify_age(age:int) -> bool:
        return age > 0

    # dunder methods -> dunder stands for double underscore (also known as magic methods), Other examples - __enter__ , __exit__ used with python's with for context management, __eq__, __add__, __str__, __repr__ for instance operations, __new__ and __init__ -> __new__ actually creates the instance then __init__ initializes the instance ,so directy using __init__ as consctructor performs __new__ to first create thenn initialize.
    def __repr__(self):
        """
        value}	str(value)
        {value!s}	str(value)
        {value!r}	repr(value)
        {value!a}	ascii(value)
        
        """
        return f"class = {self.__class__.__name__!r}, name = {self.name!r}, email = {self.email!r}, age = {self.age!r}, gender = {self.gender!r}"



# __name__ -> dunder attribute , other examples -> __dict__, __class__, etc.
if __name__ == "__main__":

    user_json: str = """
                    {
                        "name": "Anurag",
                        "email": "anuragsamal123@gmail.com",
                        "age": 23,
                        "gender": "Male"
                    }
                    """

    user_dao : dict = json.loads(user_json)

    if not User.verify_user_data(user_dao):
        print("User data is not valid")
    
    else:
        usr = User.create_user_dict(user_dao)
        print("User created successfully")
        print(repr(usr))
        print(usr) #also prints the __repr__ version if __str__ is not implemented but vice-versa is not true.

    

    