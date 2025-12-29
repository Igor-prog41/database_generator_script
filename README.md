# Script Purpose

___The main purpose of this script is to generate and populate a product database based on the structure of a filesystem directory.___

___The directory structure is treated as the source of truth for the database content.___

## Directory-Driven Data Model

The script interprets a directory tree as a structured dataset:

Each subdirectory represents a product category or tag

Files inside a subdirectory represent product-related assets (e.g. images)

The directory name is used as:

* a product name

* a tag associated with the product

Based on this structure, the script automatically creates and populates a relational SQLite database.

## What the Script Does

For each directory found in the input path, the script:

Creates a tag based on the directory name (if it does not already exist)

Selects a file from the directory as a product asset

Generates product metadata (description, price, stock amount)

Inserts the product into the products table

Links the product to its tag using a many-to-many relationship

All database tables are created automatically if they do not exist.

## Conceptual Idea

This script demonstrates how an existing filesystem structure can be used as a data source to build a normalized relational database.

In other words:

A directory hierarchy is treated as a lightweight knowledge structure that is transformed into a relational product database.

## Typical Use Cases

Initial database generation from legacy data

Prototyping product catalogs

Importing data from file-based storage

ETL-style data ingestion pipelines

Converting unstructured assets into structured data


## Testing

The project is covered with integration tests that verify the correct behavior of the script as a whole.

### Testing Approach

The tests:

run main.py as a separate process

use a temporary filesystem

create a temporary SQLite database

validate the final database state

do not require refactoring the script into functions

This approach focuses on testing real behavior, not isolated implementation details.

### How the Tests Work

pytest creates a temporary directory (tmp_path)

A test data structure is generated inside it:

data/
  milk/
    a.jpg
  cheese/
    b.jpg


The main.py script is executed via subprocess

Environment variables are used to inject:

the temporary database path (DB_PATH)

the temporary data directory (DATA_PATH)

After execution, the test connects to the database and verifies:

required tables exist

the number of products

the number of tags

correctness of many-to-many relations

After the test finishes, the temporary environment is automatically removed

### Configuration via Environment Variables

The script supports environment-based configuration:

DB_PATH — path to the SQLite database file

DATA_PATH — path to the input data directory

This allows:

fully isolated test execution

no changes to production code

safe usage in CI/CD environments

### What Is Verified

* The script runs without errors
* The database is created correctly
* Tables products, tags, and product_tags exist
* Products are inserted into the database
* Tags remain unique (UNIQUE constraint)
* Many-to-many relationships are created correctly
* Re-running the script does not break data integrity

### Running the Tests
pytest


or

pytest tests/test_main_script.py

### Why Integration Testing Was Chosen

This script acts as:

* a data generator

* a repeatable import script

For such scenarios, validating the final system state is more appropriate than unit testing individual functions.

### Summary

The tests provide confidence that:

the script works correctly in an isolated environment

future changes do not break existing behavior

data consistency is preserved across repeated runs