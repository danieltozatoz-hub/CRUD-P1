from fastapi import FastAPI, HTTPException, status
from typing import List
from bson import ObjectId

from database import db
from models import Course, CourseCreate, CourseUpdate

app = FastAPI(title="CRUD de Cursos API")

def course_helper(course) -> dict:
    course["id"] = str(course["_id"])
    del course["_id"]
    return course


@app.post("/courses", response_model=Course, status_code=status.HTTP_201_CREATED)
async def create_course(course: CourseCreate):
    course_dict = course.model_dump()
    result = await db.courses.insert_one(course_dict)
    new_course = await db.courses.find_one({"_id": result.inserted_id})
    return course_helper(new_course)


@app.get("/courses", response_model=List[Course])
async def get_courses():
    courses = []
    async for course in db.courses.find():
        courses.append(course_helper(course))
    return courses


@app.get("/courses/{id}", response_model=Course)
async def get_course(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Formato de ID inválido")
    
    course = await db.courses.find_one({"_id": ObjectId(id)})
    if course:
        return course_helper(course)
    raise HTTPException(status_code=404, detail="Curso não encontrado")


@app.put("/courses/{id}", response_model=Course)
async def update_course(id: str, course_data: CourseUpdate):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Formato de ID inválido")
    
    update_data = {k: v for k, v in course_data.model_dump().items() if v is not None}
    
    if len(update_data) >= 1:
        update_result = await db.courses.update_one(
            {"_id": ObjectId(id)}, {"$set": update_data}
        )
        
        if update_result.modified_count == 1:
            updated_course = await db.courses.find_one({"_id": ObjectId(id)})
            return course_helper(updated_course)
            
    existing_course = await db.courses.find_one({"_id": ObjectId(id)})
    if existing_course:
        return course_helper(existing_course)
    raise HTTPException(status_code=404, detail="Curso não encontrado")


@app.delete("/courses/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Formato de ID inválido")
        
    delete_result = await db.courses.delete_one({"_id": ObjectId(id)})
    if delete_result.deleted_count == 1:
        return
    
    raise HTTPException(status_code=404, detail="Curso não encontrado")