"""
File: phonebookserver.py
Server for the online phone book.
Creates one PhoneBook at start-up and shares it with
every client handler, so all clients use the same phone book.
"""

from socket import *
from phonebook import PhoneBook
from phonebookclienthandler import PhoneBookClientHandler

HOST = "localhost"
PORT = 6000
ADDRESS = (HOST, PORT)

phoneBook = PhoneBook()

server = socket(AF_INET, SOCK_STREAM)
server.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
server.bind(ADDRESS)
server.listen(5)

# The server waits for connections from clients and hands
# each socket, with the shared phone book, to a client handler
while True:
    print("Waiting for connection . . .")
    client, address = server.accept()
    print("... connected from: ", address)
    handler = PhoneBookClientHandler(client, phoneBook)
    handler.start()
