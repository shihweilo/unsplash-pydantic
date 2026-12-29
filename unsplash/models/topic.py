from datetime import datetime
from typing import Any

from pydantic import Field, HttpUrl

from ._base import Links, UnsplashModel
from .photo import Photo
from .user import User


class TopicLinks(Links):
    """Only ``self`` and ``html`` (from :class:`Links`) are guaranteed."""

    photos: HttpUrl | None = None


class Topic(UnsplashModel):
    """
    An editorial topic.

    Following the convention used by the other models, only identity fields
    are required; everything Unsplash may omit from an abbreviated topic
    object is optional.
    """

    id: str
    slug: str
    title: str
    description: str | None = None
    published_at: datetime | None = None
    updated_at: datetime | None = None
    starts_at: datetime | None = None
    ends_at: datetime | None = None
    only_submissions_after: datetime | None = None
    visibility: str | None = None
    featured: bool = False
    total_photos: int | None = None
    status: str | None = None
    media_types: list[str] = Field(default_factory=list)
    links: TopicLinks | None = None
    owners: list[User] = Field(default_factory=list)
    top_contributors: list[User] = Field(default_factory=list)
    top_contributors_last_30_days: list[User] = Field(default_factory=list)
    cover_photo: Photo | None = None
    preview_photos: list[dict[str, Any]] = Field(default_factory=list)
    current_user_contributions: list[dict[str, Any]] = Field(default_factory=list)
    total_current_user_submissions: int | None = None
