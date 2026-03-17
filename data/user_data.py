import uuid

from faker import Faker
from dataclasses import dataclass, asdict

en_faker = Faker()
ru_faker = Faker("ru_RU")

@dataclass
class UserData:
    email: str
    password: str
    name: str

    @classmethod
    def generate(cls) -> "UserData":
        return cls(
            email=f"user_{uuid.uuid4().hex}@test.ru",
            password=en_faker.password(),
            name=ru_faker.first_name(),
        )

    def to_dict(self) -> dict:
        return asdict(self)
