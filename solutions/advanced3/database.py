import os
from datetime import datetime

from pydantic import field_validator
from sqlmodel import Field, SQLModel, create_engine

VALID_LOCATIONS = ["New York", "London", "Tokyo", "Paris", "Berlin"]


# The fields a client sends. Used as the request body.
class DataRecordBase(SQLModel):
    timestamp: datetime = Field(index=True)
    location: str = Field(index=True)
    value: float
    description: str = Field(min_length=1)

    @field_validator("location")
    @classmethod
    def check_location(cls, location: str) -> str:
        if location not in VALID_LOCATIONS:
            raise ValueError(f"location must be one of {VALID_LOCATIONS}")
        return location

    @field_validator("description")
    @classmethod
    def check_description(cls, description: str) -> str:
        if description.strip() == "":
            raise ValueError("description cannot be only whitespace")
        return description.strip()


# The table in the database. The database generates the identifier.
class DataRecord(DataRecordBase, table=True):
    identifier: int | None = Field(default=None, primary_key=True)


# In Docker, DATABASE_URL points to a file on a volume so the data survives restarts
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///database.db"))


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
