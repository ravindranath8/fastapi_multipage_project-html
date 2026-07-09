from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Set up templates
templates = Jinja2Templates(directory="templates")

# Pydantic models
class Item(BaseModel):
    id: int
    name: str
    description: str

class BlogPost(BaseModel):
    id: int
    title: str
    content: str
    date: str

class TeamMember(BaseModel):
    id: int
    name: str
    role: str
    bio: str

# Sample data
items: List[Item] = [
    Item(id=1, name="Service 1", description="This is the first service."),
    Item(id=2, name="Service 2", description="This is the second service.")
]

blog_posts: List[BlogPost] = [
    BlogPost(id=1, title="Welcome to Our Blog", content="This is our first blog post, introducing our new platform.", date="2025-05-01"),
    BlogPost(id=2, title="FastAPI Tips", content="Learn how to optimize your FastAPI applications.", date="2025-05-15")
]

team_members: List[TeamMember] = [
    TeamMember(id=1, name="Alice Smith", role="Developer", bio="Alice is a skilled backend developer with expertise in FastAPI."),
    TeamMember(id=2, name="Bob Johnson", role="Designer", bio="Bob creates stunning UI/UX designs for our applications.")
]

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request, "title": "Home", "recent_posts": blog_posts[:1]})

@app.get("/about")
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request, "title": "About"})

@app.get("/contact")
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request, "title": "Contact"})

@app.post("/contact")
async def contact_submit(request: Request, name: str = Form(...), message: str = Form(...)):
    print(f"Received contact form: Name={name}, Message={message}")
    return templates.TemplateResponse("contact.html", {"request": request, "title": "Contact", "message": "Thank you for your submission!"})

@app.get("/services")
async def services(request: Request):
    return templates.TemplateResponse("services.html", {"request": request, "title": "Services", "items": items})

@app.get("/blog")
async def blog(request: Request):
    return templates.TemplateResponse("blog.html", {"request": request, "title": "Blog", "posts": blog_posts})

@app.get("/blog/{post_id}")
async def blog_detail(request: Request, post_id: int):
    post = next((post for post in blog_posts if post.id == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return templates.TemplateResponse("blog_detail.html", {"request": request, "title": post.title, "post": post})

@app.get("/team")
async def team(request: Request):
    return templates.TemplateResponse("team.html", {"request": request, "title": "Team", "members": team_members})

# API endpoints
@app.get("/api/services", response_model=List[Item])
async def get_services():
    return items

@app.get("/api/blog", response_model=List[BlogPost])
async def get_blog_posts():
    return blog_posts

@app.get("/api/team", response_model=List[TeamMember])
async def get_team():
    return team_members