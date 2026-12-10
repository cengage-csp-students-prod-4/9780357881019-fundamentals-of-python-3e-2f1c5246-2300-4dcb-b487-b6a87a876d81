"""
File: chatclienthandler.py
Programming Exercise 12.10

Client handler for chatroom. Receives ThreadSafeTranscript object from
the server, handles requests from client.
"""

from socket import *
from codecs import decode
from threading import Thread
from time import ctime

BUFSIZE = 1024
CODE = "ascii"


class ChatClientHandler(Thread):
    """Handles chatroom requests from a client."""

    def __init__(self, client, transcript):
        """Save references to the client socket and shared transcript."""
        Thread.__init__(self)
        self.client = client
        self.transcript = transcript

    def run(self):
        """Obtains name from the client, then enters
        an interactive loop to take and respond to
        requests."""
        # Establish the client's name.
        self.name = decode(self.client.recv(BUFSIZE), CODE)
        if not self.name:
            print("Client disconnected")
            self.client.close()
        else:
            print(self.name, "is connected")
            self.transcript.add(self.name + " connected at " +
                                ctime() + '\n')
            while True:
                # Push the entire transcript to the client
                self.client.send(bytes(str(self.transcript), CODE))
                message = decode(self.client.recv(BUFSIZE), CODE)
                if not message or message == "DISCONNECT":
                    print(self.name, "has disconnected")
                    message = self.name + " has disconnected at " + ctime() + '\n'
                    self.transcript.add(message)
                    self.client.close()
                    break
                else:
                    # Add the client's time-stamped message
                    message = self.name + '\n' + ctime() + '\n' + message + '\n'
                    self.transcript.add(message)
