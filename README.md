# Zomboid Accounting System

**Zomboid Accounting System** is a command-line inventory management
system for a community of survivors in the world of Project Zomboid. The
program allows users to store, view, search, and analyze item
information using CSV files.

## Features

-   Load and validate data from CSV files.
-   View the list of items with pagination support.
-   Search for items by ID and name.
-   Filter search results without case sensitivity.
-   Calculate the percentage distribution of item conditions.
-   View statistics for all items or for a specific item name.
-   Support automated testing.

## Technologies

-   Python 3.10+
-   CSV
-   argparse
-   pytest

## Project Structure

-   `models.py` --- the Item model.
-   `repository.py` --- the ItemRepository interface.
-   `csv_repository.py` --- data loading, searching, and processing.
-   `cli.py` --- the command-line user interface.
-   `data/items.csv` --- the file containing item data.
-   `tests/` --- automated tests.
-   `docs/` --- the project class diagram.

## Running the Project

Install the dependencies:

``` bash
pip install -r requirements.txt
```

List the items:

``` bash
python src/zomboid_accounting/cli.py list
```

Search by name:

``` bash
python src/zomboid_accounting/cli.py search nail
```

Get items by ID:

``` bash
python src/zomboid_accounting/cli.py get 2
```

View general statistics:

``` bash
python src/zomboid_accounting/cli.py stats
```

View statistics for a specific item name:

``` bash
python src/zomboid_accounting/cli.py stats-name Nails
```

## Testing

Run the automated tests with:

``` bash
python -m pytest -v
```

## Project Status

This version includes a library for working with CSV files and a
command-line interface with features for searching, viewing, and
analyzing data. The project architecture is designed to support further
expansion.
