from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import UUID, uuid4

from shapely.geometry.base import BaseGeometry


class AssetType(str, Enum):
    PROPERTY = "property"
    CONSTRUCTION = "construction"
    INFRASTRUCTURE = "infrastructure"
    AREA = "area"
    UNKNOWN = "unknown"


class SignalType(str, Enum):
    BUILT_UP = "built_up"
    DEMOLITION = "demolition"
    VEGETATION = "vegetation"
    WATER = "water"
    ROAD = "road"
    CONSTRUCTION = "construction"
    UNKNOWN = "unknown"


class EventType(str, Enum):
    CONSTRUCTION_STARTED = "construction_started"
    CONSTRUCTION_PROGRESS = "construction_progress"
    DEMOLITION = "demolition"
    LAND_COVER_CHANGE = "land_cover_change"
    ROAD_CHANGE = "road_change"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Asset:
    name: str
    geometry: BaseGeometry
    asset_type: AssetType = AssetType.UNKNOWN
    asset_id: UUID = field(default_factory=uuid4)
    external_ids: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Observation:
    asset_id: UUID
    observed_at: datetime
    source: str
    geometry: BaseGeometry | None = None
    item_id: str | None = None
    cloud_cover: float | None = None
    quality: float = 1.0
    metadata: dict[str, Any] = field(default_factory=dict)
    observation_id: UUID = field(default_factory=uuid4)


@dataclass(frozen=True)
class Signal:
    asset_id: UUID
    signal_type: SignalType
    observed_at: datetime
    magnitude: float
    confidence: float
    detector: str
    metadata: dict[str, Any] = field(default_factory=dict)
    signal_id: UUID = field(default_factory=uuid4)


@dataclass(frozen=True)
class Event:
    asset_id: UUID
    event_type: EventType
    start_at: datetime
    end_at: datetime | None
    confidence: float
    signal_ids: tuple[UUID, ...]
    evidence_ids: tuple[UUID, ...] = ()
    metadata: dict[str, Any] = field(default_factory=dict)
    event_id: UUID = field(default_factory=uuid4)


@dataclass(frozen=True)
class Evidence:
    subject_id: UUID
    source: str
    observed_at: datetime
    locator: str
    description: str
    confidence: float
    geometry: BaseGeometry | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    evidence_id: UUID = field(default_factory=uuid4)
