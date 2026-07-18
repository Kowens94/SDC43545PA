# SDC43545PA

README (Test Version)
Project Description
This application is a Python command‑line tool that connects to a Neo4j graph database and performs basic CRUD operations. It imports product review data from a JSON file, builds nodes and relationships automatically, and provides a menu that allows the user to interact with the graph.

This is a simplified test README meant to describe the core functionality without extra detail.

Features
Imports JSON data and creates:

Category nodes

Product nodes

Review nodes

Reviewer nodes

Automatically creates relationships:

Category → Product

Product → Review

Reviewer → Review
Provides a menu for:

Creating nodes manually

Creating relationships manually

Counting products in a category

Counting reviews by a reviewer

Deleting a category

Deleting all relationships

Deleting all nodes

Exiting the program

How It Works
The program connects to Neo4j using the Python driver.

It reads each line of the JSON dataset.

Nodes and relationships are created using MERGE to avoid duplicates.

After import, the user interacts with the graph through a menu system.

Running the Program
Install Python 3 and Neo4j.

Update the connection URI, username, and password in the script.

Place the JSON file in the same directory.

Run:
