from fastapi import APIRouter, Path
from model import Blog, BlogPost

post_router = APIRouter()

posts_list = []

@post_router.post("/post/create")
async def create_post(post: Blog) -> dict:
    posts_list.append(post)
    return {"message":"Post created successfully"}

@post_router.get("/posts")
async def retrieve_posts() -> dict:
    return {"posts": posts_list}

@post_router.get("/post/{post_id}")
async def get_single_post(post_id: int = Path(..., title="The ID of the post to retrieve.")) -> dict:
    for post in posts_list:
        if post.id == post_id:
            return {
                "post": post
            }
    return {
        "message": "Post with supplied ID doesn't exit."
    }
    
@post_router.put("/post/{post_id}")
async def update_post(post_data: BlogPost, post_id: int = Path(..., title="The ID of the post to be updated")) -> dict:
    for post in posts_list:
        if post.id == post_id:
            post.post = post_data.post
            return {
                "message": "Post updated successfully."
            }
    return {
        "message": "Post with supplied ID doesn't exist."
    }