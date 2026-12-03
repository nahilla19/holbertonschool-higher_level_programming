#!/usr/bin/python3
"""Contains the class definition of a City"""

from sqlalchemy import (Column, ForeignKey, Integer, String)
from model_state import Base


class City(Base):
    """Represent a row in the city table."""

    __tablename__ = "cities"

    id = Column(Integer, primary_key=True, autoincrement=True,
                nullable=False)
    name = Column(String(128), nullable=False)
    state_id = Column(Integer, ForeignKey("states.id"), nullable=False)
