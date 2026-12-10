"""
File: atmclienthandler.py
Project 10.6
Client handler for ATM. Receives Bank object from
the server, and accesses acccounts via login requests.

Request syntax:

LOGIN name pin
LOGOUT
BALANCE
DEPOSIT amount
WITHDRAW amount

"""

from socket import *
from codecs import decode
from threading import Thread

BUFSIZE = 1024
CODE = "ascii"

class ATMClientHandler(Thread):
    """Handles ATM requests from a client."""

    def __init__(self, client, bank):
        """Save references to the client socket and bank."""
        Thread.__init__(self)
        self.client = client
        self.bank = bank
        self.account = None

    def interpret(self, request):
        """Interprets a request and returns a message."""
        """This method does not communicate with the server / client."""
        parts = request.split()
        code = parts[0]
        if code == "LOGIN":
            self.account = self.bank.get(parts[1], parts[2])
            if self.account:
                return "SUCCESS"
            else:
                return "Name and pin not found!"
        elif code == "LOGOUT":
            self.account = None
            return "Welcome to the bank!"
        elif self.account == None:
            return "Please login first."
        elif code == "BALANCE":
            return "Balance = $" + str(self.account.getBalance())
        elif code == "DEPOSIT":
            amount = float(parts[1])
            if amount < 0:
                return "Amount must be >= 0"
            self.account.deposit(amount)
            self.bank.save()
            return "Deposit successful"
        elif code == "WITHDRAW":
            amount = float(parts[1])
            message = self.account.withdraw(amount)
            if message:
                return message
            self.bank.save()
            return "Withdrawal successful"
        else:
            return "Unknown request."

    def run(self):
        """Sends a greeting to the client, then enters
        an interative loop to take and respond to
        requests."""
        self.client.send(bytes("Welcome to the bank!", CODE))
        while True:
            request = decode(self.client.recv(BUFSIZE), CODE)
            if not request:
                print("Client disconnected")
                self.client.close()
                break
            reply = self.interpret(request)
            self.client.send(bytes(reply, CODE))
