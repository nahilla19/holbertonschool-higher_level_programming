#!/usr/bin/python3
"""List states that match the supplied name."""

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
            name_hex = sys.argv[4].encode("utf-8").hex()
            cursor.execute(
                "SELECT * FROM states "
                "WHERE BINARY name = UNHEX('{}') "
                "ORDER BY id ASC".format(name_hex)
            )
            for row in cursor:
                print(row)
        finally:
            cursor.close()
    finally:
        connection.close()
