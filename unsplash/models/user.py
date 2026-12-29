from datetime import datetime

from pydantic import HttpUrl

from ._base import Links, UnsplashModel


class UserProfileImage(UnsplashModel):
    small: HttpUrl
    medium: HttpUrl
    large: HttpUrl


class UserSocial(UnsplashModel):
    """Social handles mirrored alongside the top-level user fields."""

    instagram_username: str | None = None
    portfolio_url: HttpUrl | None = None
    twitter_username: str | None = None
    paypal_email: str | None = None


class UserLinks(Links):
    """
    Links on a user object.

    Only ``self`` and ``html`` (inherited from :class:`Links`) are guaranteed.
    Unsplash abbreviates this object when a user is embedded in another
    resource -- an embedded user's links may carry nothing but ``self``,
    ``html`` and ``photos``.
    """

    photos: HttpUrl | None = None
    likes: HttpUrl | None = None
    portfolio: HttpUrl | None = None
    following: HttpUrl | None = None
    followers: HttpUrl | None = None


class User(UnsplashModel):
    """
    An Unsplash user.

    Only ``id`` and ``username`` are guaranteed. Unsplash returns abbreviated
    user objects when a user is embedded in a photo or collection, omitting
    ``profile_image`` and some of the ``total_*`` counters, so every other
    field is optional. Check for ``None`` before use.
    """

    id: str
    username: str
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    instagram_username: str | None = None
    twitter_username: str | None = None
    portfolio_url: HttpUrl | None = None
    bio: str | None = None
    location: str | None = None
    total_likes: int | None = None
    total_photos: int | None = None
    total_collections: int | None = None
    profile_image: UserProfileImage | None = None
    links: UserLinks | None = None
    updated_at: datetime | None = None
    accepted_tos: bool | None = None
    for_hire: bool | None = None
    social: UserSocial | None = None
    total_free_photos: int | None = None
    total_promoted_photos: int | None = None
    total_illustrations: int | None = None
    total_free_illustrations: int | None = None
    total_promoted_illustrations: int | None = None
    # Only present on a topic's top_contributors_last_30_days entries.
    approved_submissions: int | None = None
