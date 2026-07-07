from typing import Generic, TypeVar, Type
from app.db.base import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseService(Generic[ModelType]):
    def __init__(self, repository):
        self.repository = repository
