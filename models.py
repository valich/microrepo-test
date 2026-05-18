from dataclasses import dataclass
from typing import Optional


class ValidationError(Exception):
    """Custom exception for validation failures."""

    pass


@dataclass
class Address:
    street: str
    city: str
    zip_code: str


class User:
    """Represents a user in the system."""

    DEFAULT_ROLE: str = "viewer"

    def __init__(self, name: str, email: str, address: Optional[Address] = None):
        self.name = name
        self.email = email
        self.address = address
        self.role: str = self.DEFAULT_ROLE

    def validate(self) -> bool:
        if not self.name or not self.email:
            raise ValidationError("Name and email are required")
        return "@" in self.email

    def full_info(self) -> str:
        addr = self.address.city if self.address else "unknown"
        return f"{self.name} <{self.email}> ({addr})"
