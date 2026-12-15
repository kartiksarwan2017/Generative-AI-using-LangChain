from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# ********************** BASIC EXAMPLES *************************
# class Student(BaseModel):
#     name: str

# new_student = {'name': 'Krishna'}

# # we can able to validate the data it should be of type string
# # new_student = {'name': 32}

# student = Student(**new_student)

# print(student)
# print(type(student))


# ********************** DEFAULT VALUES *************************
class Student(BaseModel):
    name: str = 'Krishna'

new_student = {}

# we can able to validate the data it should be of type string
# new_student = {'name': 32}

student = Student(**new_student)

# print(student)
# print(type(student))

# we can access the attributes of the class object using dot operator
# print(student.name)


# ******************* Optional Fields ***********************
class Student(BaseModel):
    name: str = 'Krishna'
    age: Optional[int] = None

# new_student = {}
# student = Student(**new_student)

# print(student.name)
# print(student)

new_student = {'age': 32}
student = Student(**new_student)
# print(student)


# *************** Coerce **********************
class Student(BaseModel):
    name: str = 'Krishna'
    age: Optional[int] = None


# here in this case, we are assigning age value as string still it works, because pydantic does the imlicit conversion. We will still get 32 integer as output
new_student = {'age': '32'}
student = Student(**new_student)
# print(student)


# **************** Builtin Validation ****************
class Student(BaseModel):
    name: str = 'Krishna'
    age: Optional[int] = None
    email: EmailStr

# error: value is not a valid email address: An email address must have an @-sign.
# new_student = {'age': '32', 'email': 'abc'}

new_student = {'age': '32', 'email': 'abc@gmail.com'}
student = Student(**new_student)
# print(student)


# ****************** Field Function -> Default Values, Constraints, Description, Regex expressions
class Student(BaseModel):
    name: str = 'Krishna'
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5, description='A decimal value representing the cgpa of the student')


# error: Input should be less than 10 [type=less_than, input_value=12, input_type=int]
# new_student = {'age': '32', 'email': 'abc@gmail.com', 'cgpa': 12}
# student = Student(**new_student)

# new_student = {'age': '32', 'email': 'abc@gmail.com', 'cgpa': 5}
# student = Student(**new_student)
# print(student)

new_student = {'age': '32', 'email': 'abc@gmail.com'}
student = Student(**new_student)
# print(student)

# we can convert the object into python dictionary or json
# print(dict(student))

student_dict = dict(student)
# print(student_dict['age'])

student_json = student.model_dump_json()
# print(student_json)









