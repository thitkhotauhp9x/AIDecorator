from typing import Annotated

from fastapi import FastAPI
from fastapi.params import Form
from pydantic import BaseModel, SecretStr
from starlette.responses import Response

from .translate import translate as tr
from .create_instruction import create_instruction as ci
from .create_rule import create_rule as cr

app = FastAPI()


class AppSetting(BaseModel):
    api_key: SecretStr


@app.post("/settings")
async def settings(app_settings: Annotated[AppSetting, Form(...)]):
    pass


@app.post("/translate")
async def translate(content: str):
    response = tr(content)
    return Response(content=response, media_type="text/markdown")


@app.post("/create/instructions")
async def create_instruction(content: str):
    response = ci(content)
    return Response(content=response, media_type="text/markdown")


@app.post("/create/rules")
async def create_rule(content: str):
    response = cr(content)
    return Response(content=response, media_type="text/markdown")
