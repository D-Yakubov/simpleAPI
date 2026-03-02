from pydantic import BaseModel
from typing import List

class Blog(BaseModel):
    id: int
    item: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "item": "Example schema!"
                }
            ]
        }
    }
    
class BlogItem(BaseModel):
    item: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "item": "somthing!",
                }
            ]
        }
    }
    
class BlogItems(BaseModel):
    posts: List[BlogItem]
    
    model_config = {
        "json_schema_extra": {
            "examples": {
                "posts": [
                    {
                        "item": "Example schema 1!"
                    },
                    {
                        "item": "Example schema 2!"
                    }
                ]
            }
        }
    }