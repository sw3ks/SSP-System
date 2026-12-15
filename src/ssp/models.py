"""Small, validated data models for non-identifying practice responses."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PracticeResponse:
    """One scored response; no voice recording or personal identifier is stored."""

    contrast_id: str
    correct: bool
    item_id: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.contrast_id, str) or not self.contrast_id.strip():
            raise ValueError("contrast_id must be a non-empty string")
        if not isinstance(self.correct, bool):
            raise TypeError("correct must be a boolean")
        if self.item_id is not None and (
            not isinstance(self.item_id, str) or not self.item_id.strip()
        ):
            raise ValueError("item_id must be None or a non-empty string")
