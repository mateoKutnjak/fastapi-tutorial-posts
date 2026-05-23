from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

# * Where are static files located
# * First argument: the URL path to access the static files
# * Second argument: the directory where the static files are located
# * Third argument: name for referencing inside templates
app.mount("/static", StaticFiles(directory="static"), name="static")

# * Where are templates located
templates = Jinja2Templates(directory="templates")

posts = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]

# * We can stack multiple decorators on a single
# * function to allow it to handle multiple routes.

# * response_class=HTMLResponse tells FastAPI to
# * return the response as HTML instead of JSON.

# Deleted code

# @app.get("/", response_class=HTMLResponse)
# @app.get("/home", response_class=HTMLResponse)
# def home(request: Request):
#    return f'<h1>{posts[0]["Title"]}</h1>'


# * Request object is required to render the template,
# * so we need to pass it to the TemplateResponse.

# * Send data to templete using TemplateResponse
# * and passing a dictionary of data to the template.


@app.get("/")
@app.get("/home")
def home(request: Request):
    return templates.TemplateResponse(
        request, "home.html", {"posts": posts, "title": "These are my posts!"}
    )


# * In templates we can use url_for where we 
# * put function name to generate the URL for 
# * that function. Example:
# * <a href="{{ url_for('post_page', post_id=post.id) }}">Home</a>

@app.get("/posts/{post_id}")
def post_page(request: Request, post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return templates.TemplateResponse(
                request, "post.html", {"post": post, "title": post["title"]}
            )

    # ! Do not forget to raise HttpException
    raise HTTPException(status_code=404, detail="Post not found")



@app.get("/api/posts")
def get_posts():
    return posts


@app.get("/api/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


# * Error handling with different decorator for different exceptions
# * Notice parameters we receive (request and exception)
# * Handles all HTTP exceptions, including 404, 500, etc. 
# * for both API and HTML routes.

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )

# * Validation errors for routes like 
# * /api/posts/string
# * This only handles 422 error 
# * Notice decorator which receives RequestValidationError instead of StarletteHTTPException

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )