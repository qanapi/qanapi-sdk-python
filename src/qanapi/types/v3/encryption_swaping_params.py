# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["EncryptionSwapingParams"]


class EncryptionSwapingParams(TypedDict, total=False):
    proxy: Required[str]

    data: Required[SequenceNotStr[str]]
    """The encrypted strings to swap, in any order."""
