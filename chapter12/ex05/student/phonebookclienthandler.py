"""
File: phonebookclienthandler.py
Client handler for the online phone book.
All handlers share the single PhoneBook object created by the server.

Requests from the client:
    FIND|name           -> the number, or a "not found" message
    ADD|name|number     -> a confirmation message
"""

from codecs import decode
from threading import Thread

BUFSIZE = 1024
CODE = "ascii"

class PhoneBookClientHandler(Thread):
    """Handles a session between the phone book and a client."""

    def __init__(self, client, phoneBook):
        Thread.__init__(self)
        self.client = client
        self.phoneBook = phoneBook

    def run(self):
        self.client.send(bytes("Welcome to the phone book!", CODE))
        while True:
            message = decode(self.client.recv(BUFSIZE), CODE)
            if not message:
                print("Client disconnected")
                self.client.close()
                break
            self.client.send(bytes(self.handleRequest(message), CODE))

    def handleRequest(self, message):
        """Carries out one request and returns the reply."""
        parts = message.split("|")
        command = parts[0]
        if command == "FIND" and len(parts) == 2:
            name = parts[1]
            number = self.phoneBook.find(name)
            if number is None:
                return name + " is not in the phone book."
            return name + ": " + number
        elif command == "ADD" and len(parts) == 3:
            name, number = parts[1], parts[2]
            self.phoneBook.add(name, number)
            return name + " added with number " + number + "."
        else:
            return "Unknown request."
