from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Courses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadCourses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None


class ReadStudents(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    course_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True

