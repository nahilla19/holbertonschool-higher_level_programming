#!/usr/bin/python3
"""Script that prints all city"""

import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from model_city import City
from model_state import Base, State


if __name__ == "__main__":
    username, password, database = sys.argv[1:4]
    engine = create_engine(
        f"mysql+mysqldb://{username}:{password}"
        f"@localhost:3306/{database}"
    )
    with Session(engine) as session:
        rows = (
            session.query(City, State.name)
            .join(State, City.state_id == State.id)
            .order_by(City.id)
        )
        for city, state_name in rows:
            print(f"{state_name}: ({city.id}) {city.name}")
