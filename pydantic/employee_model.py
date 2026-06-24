from pydantic import BaseModel, Field

class Employee(BaseModal):
    ind:int
    name:str = Field(
        ..., # this mean the required fields and it is not optional
        min_length=3,
        max_length=50,
        description="The name of the employee",
        examples=["John Doe", "Jane Smith"] # example value for documantaiton
    )
    department: Optional[str] = "General"
    salary:float = Field(
        ...,
        ge=10000,
        
    )