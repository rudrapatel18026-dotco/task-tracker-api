from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from routers.employee_router import employeeRouter

app = FastAPI(
    title="FastAPI",
    version="0.1.0",
)

app.include_router(employeeRouter)

static_dir = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")
