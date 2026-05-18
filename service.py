from typing import List
from models import User, Address, ValidationError


class UserService:
    """Manages user lifecycle."""

    def __init__(self):
        self.users: List[User] = []

    def create_user(self, name: str, email: str, city: str = "Unknown") -> User:
        address = Address(street="", city=city, zip_code="")
        user = User(name=name, email=email, address=address)
        if not user.validate():
            raise ValidationError("Invalid user")
        self.users.append(user)
        return user

    def find_by_email(self, email: str) -> User | None:
        for user in self.users:
            if user.email == email:
                return user
        return None

    def list_info(self) -> List[str]:
        return [u.full_info() for u in self.users]
