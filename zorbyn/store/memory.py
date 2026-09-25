from __future__ import annotations

from dataclasses import dataclass, field

from zorbyn.assets.passport import AssetPassport


@dataclass
class MemoryStore:
    """Deterministic repository used by the API and local development.

    Production storage can implement the same operations against PostGIS.
    """

    assets: dict[str, AssetPassport] = field(default_factory=dict)

    def put_asset(self, passport: AssetPassport) -> AssetPassport:
        self.assets[passport.asset_id] = passport
        return passport

    def get_asset(self, asset_id: str) -> AssetPassport | None:
        return self.assets.get(asset_id)

    def list_assets(self) -> list[AssetPassport]:
        return list(self.assets.values())


store = MemoryStore()
