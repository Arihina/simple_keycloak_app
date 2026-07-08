from typing import Generic, Type, TypeVar
import logging

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import User, Note


T = TypeVar("T")

logger = logging.getLogger(__name__)


class BaseDAO(Generic[T]):
    model: Type[T] = None  # type: ignore

    def __init__(self, session: AsyncSession):
        self._session = session

        if self.model is None:
            raise ValueError(
                "Модель должна быть указана в дочернем классе"
            )

    async def find_one_or_none_by_id(
        self,
        data_id: int | str
    ) -> T | None:

        try:
            query = select(self.model).filter_by(id=data_id)

            result = await self._session.execute(query)

            record = result.scalar_one_or_none()

            logger.info(
                f"Запись {self.model.__name__} "
                f"с ID {data_id} "
                f"{'найдена' if record else 'не найдена'}"
            )

            return record

        except SQLAlchemyError as e:
            logger.error(
                f"Ошибка при поиске записи {data_id}: {e}"
            )
            raise


class UserDAO(BaseDAO[User]):
    model = User


class NoteDAO(BaseDAO[Note]):
    model = Note
