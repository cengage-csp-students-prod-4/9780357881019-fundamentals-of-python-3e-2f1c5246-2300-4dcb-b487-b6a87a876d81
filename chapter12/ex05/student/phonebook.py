"""
File: phonebook.py
Data model for an online phone book.
The phone book is saved in a pickled file on the server's computer.
"""

import os.path
import pickle
from threading import Lock

class PhoneBook():
    """Represents a phone book of names and phone numbers."""

    def __init__(self, fileName = "phonebook.dat"):
        """Loads the phone book from fileName if the file exists;
        otherwise starts with an empty phone book."""
        self.fileName = fileName
        self.lock = Lock()
        if os.path.exists(fileName):
            with open(fileName, "rb") as fileObj:
                self.entries = pickle.load(fileObj)
        else:
            self.entries = {}

    def find(self, name):
        """Returns the phone number for name, or None if
        name is not in the phone book."""
        with self.lock:
            return self.entries.get(name, None)

    def add(self, name, number):
        """Adds (or updates) name and number, then saves
        the phone book to its file."""
        with self.lock:
            self.entries[name] = number
            self.save()

    def save(self):
        """Saves the phone book to its file."""
        with open(self.fileName, "wb") as fileObj:
            pickle.dump(self.entries, fileObj)

    def __str__(self):
        """Returns a string with one entry per line."""
        with self.lock:
            return "\n".join(name + ": " + self.entries[name]
                             for name in sorted(self.entries))
