# Python - Object-relational mapping

This project explores using Python to work with MySQL databases and object-relational mapping.

## Task 0: Get all states

`0-select_states.py` connects to a MySQL database on `localhost:3306` and prints every row in the `states` table, ordered by ascending `id`.

```sh
./0-select_states.py <mysql_username> <mysql_password> <database_name>
```

The script requires the `MySQLdb` Python module and access to the specified database.
