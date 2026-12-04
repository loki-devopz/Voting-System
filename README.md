# Campus Voting System

A Python and SQLite console voting application.

## Run

```powershell
python main.py
```

The program automatically creates `voting.db` and a sample election on its first run.

You can also run `python voting_system.py`; it remains as a compatibility entry point.

## Project structure

- `main.py` - console menu and application loop
- `config.py` - application constants and settings
- `utils.py` - input validation and string formatting helpers
- `database.py` - SQLite connection and table initialization
- `election_service.py` - election CRUD and status operations
- `candidate_service.py` - candidate CRUD and JOIN queries
- `voter_service.py` - voter registration and vote casting
- `report_service.py` - aggregate results and statistical summaries
- `voting_system.py` - compatibility entry point

## Python and SQL concepts used

The project uses variables, data types, strings, integers, floats, lists,
dictionaries, functions, modules, imports, global variables, conditionals,
`while` and `for` loops, `break`, `return`, `*args`, lambdas, `map`, both
comprehensions, type casting, exceptions and `ValueError`, string methods,
F-strings, built-in functions, list and dictionary methods, docstrings,
string formatting, `datetime`, `statistics`, `if __name__ == "__main__"`,
tuple unpacking, and ternary expressions.

The SQLite database uses tables and foreign-key relationships, primary and
foreign keys, `AUTOINCREMENT`, `NOT NULL`, `REAL`, `TEXT`, parameterized
queries, connections, cursors, CRUD statements, `WHERE`, `commit()`,
`close()`, `fetchall()`, `fetchone()`, `rowcount`, joins, aggregate functions,
`GROUP BY`, and `ORDER BY`.
