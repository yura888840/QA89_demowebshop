from dataclasses import dataclass, field

@dataclass
class User:
        first_name: str
        last_name: str
        email: str
        password: str = field(repr=False)