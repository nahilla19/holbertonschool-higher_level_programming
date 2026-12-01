#!/usr/bin/python3
"""Script that prints the first State"""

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
        state = session.query(State).order_by(State.id.asc()).first()
        if state is None:
            print("Nothing")
        else:
            print(f"{state.id}: {state.name}")
