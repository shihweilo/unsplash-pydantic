from datetime import datetime
from typing import Any

from pydantic import Field, HttpUrl

from ._base import Links, UnsplashModel
from .user import User


class PhotoUrls(UnsplashModel):
    raw: HttpUrl
    full: HttpUrl
    regular: HttpUrl
    small: HttpUrl
    thumb: HttpUrl
    small_s3: HttpUrl | None = None


class PhotoLinks(Links):
    download: HttpUrl | None = None
    download_location: HttpUrl | None = None


class Exif(UnsplashModel):
    make: str | None = None
    model: str | None = None
    name: str | None = None
    exposure_time: str | None = None
    aperture: str | None = None
    focal_length: str | None = None
    iso: int | None = None


class LocationPosition(UnsplashModel):
    latitude: float | None = None
    longitude: float | None = None


class Location(UnsplashModel):
    name: str | None = None
    city: str | None = None
    country: str | None = None
    position: LocationPosition | None = None


class TopicSubmission(UnsplashModel):
    """Status of a photo's submission to a topic."""

    status: str | None = None
    approved_on: datetime | None = None


class Photo(UnsplashModel):
    """
    A photo.

    ``id`` and ``urls`` are always present. The remaining core fields
    (``links``, ``user``, dimensions) are present on every photo this client
    returns, but counters and timestamps that Unsplash omits from abbreviated
    responses are optional.
    """

    id: str
    slug: str | None = None
    alternative_slugs: dict[str, str] = Field(default_factory=dict)
    asset_type: str | None = None
    created_at: datetime
    promoted_at: datetime | None = None
    updated_at: datetime | None = None
    width: int
    height: int
    color: str | None = None
    blur_hash: str | None = None
    description: str | None = None
    alt_description: str | None = None
    short_description: str | None = None
    urls: PhotoUrls
    links: PhotoLinks
    likes: int | None = None
    liked_by_user: bool = False
    user: User
    current_user_collections: list[dict[str, Any]] = Field(default_factory=list)
    sponsorship: dict[str, Any] | None = None
    exif: Exif | None = None
    location: Location | None = None
    views: int | None = None
    downloads: int | None = None
    topics: list[dict[str, Any]] = Field(default_factory=list)
    topic_submissions: dict[str, TopicSubmission] = Field(default_factory=dict)
    breadcrumbs: list[dict[str, Any]] = Field(default_factory=list)
    bookmarked: bool | None = None
