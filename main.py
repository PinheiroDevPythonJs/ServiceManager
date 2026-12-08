from starlette.applications import Starlette
from starlette.staticfiles import StaticFiles
from reactpy import html
from reactpy.backend.starlette import configure, Options
from ServiceManager.react.service_manager import AppServiceManager


app = Starlette()

app.mount('/static', StaticFiles(directory='static'), name='static')

configure(
    app=app, 
    component=AppServiceManager, 
    options=Options(
        head=html.head(
            html.title('Service Manager'),
            html.link({"rel": "stylesheet", "href": "./static/style.css"})
        )
    )
)
  