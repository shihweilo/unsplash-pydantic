from datetime import datetime
from typing import Any

from pydantic import Field, HttpUrl

from ._base import Links, UnsplashModel
from .photo import Photo
from .user import User


class CollectionLinks(Links):
    """Only ``self`` and ``html`` (from :class:`Links`) are guaranteed."""

    photos: HttpUrl | None = None
    related: HttpUrl | None = None


class CollectionMeta(UnsplashModel):
    """SEO metadata attached to a collection."""

    title: str | None = None
    description: str | None = None
    index: bool | None = None


class Collection(UnsplashModel):
    """
    A collection of photos.

    ``id``, ``title``, ``links`` and ``user`` are always present; timestamps
    and counters are optional because Unsplash omits them from abbreviated
    collection objects.
    """

    id: str
    title: str
    description: str | None = None
    published_at: datetime | None = None
    last_collected_at: datetime | None = None
    updated_at: datetime | None = None
    featured: bool = False
    total_photos: int | None = None
    total_plus: int | None = None
    private: bool = False
    share_key: str | None = None
    links: CollectionLinks
    user: User
    cover_photo: Photo | None = None
    preview_photos: list[dict[str, Any]] = []
    meta: CollectionMeta | None = None
    media_types: list[str] = Field(default_factory=list)
