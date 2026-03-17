from dataclasses import dataclass
from typing import List


@dataclass
class OrderData:
    ingredients: List[str]

    def to_dict(self) -> dict:
        return {
            "ingredients": self.ingredients
        }

    @classmethod
    def valid(cls, ingredients: List[str]):
        return cls(ingredients=ingredients)

    @classmethod
    def empty(cls):
        return cls(ingredients=[])

    @classmethod
    def invalid_hash(cls):
        return cls(ingredients=["invalid_hash_123"])
