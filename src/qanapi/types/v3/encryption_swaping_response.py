# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["EncryptionSwapingResponse", "Error"]


class Error(BaseModel):
    index: int
    """The position of the failed string in the request's data array."""

    message: str


class EncryptionSwapingResponse(BaseModel):
    data: List[Optional[str]]
    """The swapped strings in the same order as the request. A failed string is null."""

    errors: List[Error]
    """One entry for each string that failed. Empty when every string was swapped."""
