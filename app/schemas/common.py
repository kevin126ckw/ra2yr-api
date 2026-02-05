from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel

DataT = TypeVar('DataT')

class ResResult(BaseModel, Generic[DataT]):
    code: str = "200"
    message: str = "Success"
    data: Optional[DataT] = None
