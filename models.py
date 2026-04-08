from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class CourseBase(BaseModel):
    title: str
    instructor: str
    duration_hours: int
    category: str

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    instructor: Optional[str] = None
    duration_hours: Optional[int] = None
    category: Optional[str] = None

class Course(CourseBase):
    model_config = ConfigDict(populate_by_name=True)
    
    id: Optional[str] = Field(alias="_id", default=None)