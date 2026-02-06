from pydantic import BaseModel

class Blog(BaseModel):
    id: int
    post: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "post": "Example schema!"
                }
            ]
        }
    }
    
class BlogPost(BaseModel):
    post: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "post": "somthing!",
                }
            ]
        }
    }