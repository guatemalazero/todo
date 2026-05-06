from typing import Any
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class BaseDataclass:

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
    
    def to_dict_filters(self) -> dict[str, Any]:
        return {
            k: v for k, v in asdict(self).items() if v is not None
        }