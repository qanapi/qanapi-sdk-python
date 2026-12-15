# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["LogQanapiFlowResponse", "Data", "DataMetadata", "Link"]


class DataMetadata(BaseModel):
    google_resource_id: Optional[str] = None

    smime_message_id: Optional[str] = None


class Data(BaseModel):
    action: Optional[str] = None

    configuration_id: Optional[int] = None

    created_at: Optional[datetime] = None

    email: Optional[str] = None

    metadata: Optional[DataMetadata] = None

    request_id: Optional[str] = None

    type: Optional[str] = None


class Link(BaseModel):
    active: Optional[bool] = None

    label: Optional[str] = None

    page: Optional[int] = None

    url: Optional[str] = None


class LogQanapiFlowResponse(BaseModel):
    current_page: Optional[int] = None

    data: Optional[List[Data]] = None

    first_page_url: Optional[str] = None

    from_: Optional[int] = FieldInfo(alias="from", default=None)

    last_page: Optional[int] = None

    last_page_url: Optional[str] = None

    links: Optional[List[Link]] = None

    next_page_url: Optional[str] = None

    path: Optional[str] = None

    per_page: Optional[int] = None

    prev_page_url: Optional[str] = None

    to: Optional[int] = None

    total: Optional[int] = None
