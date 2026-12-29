import datetime

from ._base import UnsplashModel


class HistoricalValue(UnsplashModel):
    """A single point in a historical statistics series."""

    date: datetime.date | None = None
    value: int | None = None


class HistoricalData(UnsplashModel):
    """The historical breakdown attached to a statistic."""

    change: int | None = None
    average: int | None = None
    resolution: str | None = None
    quantity: int | None = None
    values: list[HistoricalValue] = []


class Statistic(UnsplashModel):
    """A single counter with its historical series."""

    total: int | None = None
    historical: HistoricalData | None = None


class PhotoStatistics(UnsplashModel):
    """Statistics for a single photo."""

    id: str | None = None
    slug: str | None = None
    downloads: Statistic | None = None
    views: Statistic | None = None


class UserStatistics(UnsplashModel):
    """Statistics for a single user."""

    id: str | None = None
    username: str | None = None
    downloads: Statistic | None = None
    views: Statistic | None = None


class TotalStats(UnsplashModel):
    """Platform-wide totals from ``GET /stats/total``."""

    total_photos: int | None = None
    photo_downloads: int | None = None
    photos: int | None = None
    downloads: int | None = None
    views: int | None = None
    photographers: int | None = None
    pixels: int | None = None
    downloads_per_second: int | None = None
    views_per_second: int | None = None
    developers: int | None = None
    applications: int | None = None
    requests: int | None = None


class MonthStats(UnsplashModel):
    """Trailing-month totals from ``GET /stats/month``."""

    downloads: int | None = None
    views: int | None = None
    new_photos: int | None = None
    new_photographers: int | None = None
    new_pixels: int | None = None
    new_developers: int | None = None
    new_applications: int | None = None
    new_requests: int | None = None
