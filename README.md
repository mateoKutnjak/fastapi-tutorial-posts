Quick start from empty project

uv init

uv add fastapi\[standard\]

uv run fastapi dev main.py

(chat_gpt) quick guide how to use {% %} stuff in junja2 templates

decorator for handling exception

@app.exception_handler(ScarletteHTTPException)
def route_name(request: Request, exception: R)

running route as def 