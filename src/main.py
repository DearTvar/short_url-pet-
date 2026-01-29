from contextlib import asynccontextmanager
from typing import Annotated, AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Body, Depends, FastAPI, status, HTTPException
from fastapi.responses import RedirectResponse
from src.database.database import engine, new_session
from src.database.models import Base
from src.exceptions import CodeAlreadyExistsError, NoLongUrlFoundError
from src.service import generate_short_url, get_url_by_code


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with new_session() as session:
        yield session

@app.post("/short_url")
async def generate_code(
    long_url: Annotated[str, Body(embed=True)],
    session: Annotated[AsyncSession, Depends(get_session)],
):
    try:
        new_code = await generate_short_url(long_url, session)
    except CodeAlreadyExistsError:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return {'data': new_code}


@app.get("/{code}")
async def redirect_to_url(
    code: str,
    session: Annotated[AsyncSession, Depends(get_session)],
    ):
    try:
        long_url = await get_url_by_code(code, session)
    except NoLongUrlFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return RedirectResponse(url=long_url, status_code=status.HTTP_302_FOUND)
