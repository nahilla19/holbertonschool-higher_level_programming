#!/usr/bin/python3
"""List state that lists all cities."""

import sys

import MySQLdb


if __name__ == "__main__":
    connection = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3],
    )
    try:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT cities.id, cities.name, states.name "
                "FROM cities "
                "JOIN states ON cities.state_id = states.id "
                "ORDER BY cities.id ASC"
            )
            for row in cursor:
                print(row)
        finally:
            cursor.close()
    finally:
        connection.close()
