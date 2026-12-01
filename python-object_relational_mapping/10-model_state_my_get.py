#!/usr/bin/python3
"""Scrip that prints the state with the name"""

import sys
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State

if __name__ == "__main__":
    url = URL.create(
        "mysql+mysqldb",
        username=sys.argv[1],
        password=sys.argv[2],
        host="localhost",
        port=3306,
        database=sys.argv[3],
    )
    engine = create_engine(url)

    with Session(engine) as session:
        state = (
            session.query(State)
            .filter_by(name=sys.argv[4])
            .first()
        )
        print(state.id if state is not None else "Not found")
