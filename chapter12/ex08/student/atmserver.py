"""
File: atmserver.py
Project 10.6
Server for providing ATM access.
Uses client handlers to handle clients' requests.
"""

import os
from socket import *
from atmclienthandler import ATMClientHandler
from bank import Bank, createBank

HOST = "localhost"
PORT = 5000
BUFSIZE = 1024
ADDRESS = (HOST, PORT)
CODE = "ascii"
FILENAME = "bank.dat"

server = socket(AF_INET, SOCK_STREAM)
server.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
server.bind(ADDRESS)
server.listen(5)

# Load the accounts from the file, or make a new bank the first time
if os.path.exists(FILENAME):
    bank = Bank(FILENAME)
else:
    bank = createBank(5)
    bank.save(FILENAME)
# Show the account credentials for testing
print(bank)

"""The server now just waits for connections from clients and hands sockets off to client handlers"""
while True:
    print("Waiting for connection . . .")
    client, address = server.accept()
    print("... connected from: ", address)
    handler = ATMClientHandler(client, bank)
    handler.start()
