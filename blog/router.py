from fastapi import APIRouter, Path, HTTPException, status
from model import Blog, BlogItem, BlogItems

post_router = APIRouter()

posts_list = []

@post_router.post("/post/create")
async def create_post(post: Blog) -> dict:
    posts_list.append(post)
    return {"message":"Post created successfully"}

@post_router.get("/posts", response_model=BlogItems)
async def retrieve_posts() -> dict:
    return {"posts": posts_list}

@post_router.get("/post/{post_id}")
async def get_single_post(post_id: int = Path(..., title="The ID of the post to retrieve.")) -> dict:
    for post in posts_list:
        if post.id == post_id:
            return {
                "post": post
            }
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail="Post with supplied ID doesn't exit.",
    )
    
@post_router.put("/post/{post_id}")
async def update_post(post_data: BlogItem, post_id: int = Path(..., title="The ID of the post to be updated")) -> dict:
    for post in posts_list:
        if post.id == post_id:
            post.item = post_data.item
            return {
                "message": "Post updated successfully."
            }
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = "Post with supplied ID doesn't exist.",
    )
    

@post_router.delete("/post/{post_id}")
async def delete_single_post(post_id: int) -> dict:
    for index in range(len(posts_list)):
        post = posts_list[index]
        if post.id == post_id:
            posts_list.pop(index)
            return {
                "message": "Post deleted successfully."
            }
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = "Post with supplied ID doesn't exist."
    )
    
@post_router.delete("/post")
async def delete_all_post() -> dict:
    posts_list.clear()
    return {
        "message": "Posts deleted successfully."
    }