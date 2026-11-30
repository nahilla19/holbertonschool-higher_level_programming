#!/usr/bin/python3
"""List all states with a name starting with N from the data base."""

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
                "SELECT * FROM states "
                "WHERE BINARY name LIKE 'N%' "
                "ORDER BY id ASC"
            )
            for row in cursor:
                print(row)
        finally:
            cursor.close()
    finally:
        connection.close()
