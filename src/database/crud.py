from src.database.models import ShortURL
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from src.exceptions import CodeAlreadyExistsError

async def add_code_to_db(
    code: str,
    long_url: str,
    session: AsyncSession,
):
    new_code = ShortURL(
        code=code,
        long_url=long_url
    )
    session.add(new_code)
    try:
        await session.commit()
    except IntegrityError:
        raise CodeAlreadyExistsError
        
        

async def get_long_url_by_code_from_db(code: str, session: AsyncSession) -> str | None:
    query = select(ShortURL).filter_by(code=code)
    result = await session.execute(query)
    res: ShortURL | None = result.scalar_one_or_none()
    return res.long_url if res.long_url else None
