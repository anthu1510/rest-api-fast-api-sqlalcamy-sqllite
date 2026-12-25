from argon2 import PasswordHasher

from src.db import Base
from sqlalchemy import Column, Integer, String, DateTime, func
from pwdlib import PasswordHash


class UserModal(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    status = Column(String, nullable=False, default="active")

    # Automatic timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),
                        server_default=func.now(), onupdate=func.now())

    def password_hashed(self):
        hasher = PasswordHash.recommended()
        self.password = hasher.hash(self.password)
