#!/usr/bin/python3
"""Script that changes the name of a State"""


import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from model_state import Base, State

if __name__ == "__main__":
    username, password, database = sys.argv[1:4]
    engine = create_engine(
        f"mysql+mysqldb://{username}:{password}"
        f"@localhost:3306/{database}"
    )
    session = sessionmaker(bind=engine)()
    state = session.get(State, 2)
    if state is not None:
        state.name = "New Mexico"
        session.commit()
    session.close()
