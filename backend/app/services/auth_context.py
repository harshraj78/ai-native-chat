from dataclasses import dataclass


@dataclass(frozen=True)
class CurrentUser:
    id: str
    clerk_id: str
    email: str
    is_pro: bool
