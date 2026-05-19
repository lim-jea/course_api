from pydantic import BaseModel


class Todo(BaseModel):
    id: int
    item: str


class course_record(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str
