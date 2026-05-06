from fastapi import FastAPI
import uvicorn
from todo import todo_router
import json

app = FastAPI()

def load_course_record():
    with open("courses.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def save_course_record(course_name: str, year: str, semester: str, grade: str):
    data = load_course_record()
        
    data.append({
        "course_name": course_name,
        "year": year,
        "semester": semester,
        "grade": grade
    })

    with open("courses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/courses")
async def read_courses():
    return load_course_record()

@app.post("/courses")
async def create_course(course: dict):
    save_course_record(
        course_name=course["course_name"],
        year=course["year"],
        semester=course["semester"],
        grade=course["grade"]
    )
    return course


app.include_router(todo_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
