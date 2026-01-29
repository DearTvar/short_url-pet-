from sqlalchemy.ext.asyncio import AsyncSession
from src.database.crud import add_code_to_db, get_long_url_by_code_from_db
from src.exceptions import CodeAlreadyExistsError, NoLongUrlFoundError
from src.shortener import generate_random_code


async def generate_short_url(
    long_url: str,
    session: AsyncSession,
) -> str:
    async def _generate_code_and_add_to_db() -> str:
        code = generate_random_code()
        await add_code_to_db(
            code, long_url, session
        )
        return code
    
    for attempt in range(5):
        try:
            code = await _generate_code_and_add_to_db()
            return code
        except CodeAlreadyExistsError as ex:
            if attempt == 4:
                raise CodeAlreadyExistsError from ex
        
    return code

async def get_url_by_code(code: str, session: AsyncSession) -> str:
    long_url = await get_long_url_by_code_from_db(code, session)
    if not long_url:
        raise NoLongUrlFoundError()
    return long_url
