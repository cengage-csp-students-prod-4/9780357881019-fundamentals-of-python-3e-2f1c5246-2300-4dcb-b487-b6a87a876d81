"""
File: phonebookclient.py
GUI-based client for the online phone book.
"""

from socket import *
from codecs import decode
from breezypythongui import EasyFrame

HOST = "localhost"
PORT = 6000
BUFSIZE = 1024
ADDRESS = (HOST, PORT)
CODE = "ascii"

class PhoneBookClient(EasyFrame):
    """Represents the client's window."""

    COLOR = "#CCEEFF"      # Light blue

    def __init__(self):
        """Initialize the window and widgets."""
        EasyFrame.__init__(self, title = "Phone Book",
                           background = PhoneBookClient.COLOR)
        self.statusLabel = self.addLabel(text = "Want to connect?",
                                         row = 0, column = 0,
                                         columnspan = 3,
                                         background = PhoneBookClient.COLOR)
        self.findBtn = self.addButton(row = 1, column = 0,
                                      text = "Find",
                                      command = self.find,
                                      state = "disabled")
        self.addBtn = self.addButton(row = 1, column = 1,
                                     text = "Add",
                                     command = self.add,
                                     state = "disabled")
        self.connectBtn = self.addButton(row = 1, column = 2,
                                         text = "Connect",
                                         command = self.connect)

    def sendRequest(self, request):
        """Sends a request to the server and shows its reply."""
        self.server.send(bytes(request, CODE))
        reply = decode(self.server.recv(BUFSIZE), CODE)
        if not reply:
            self.messageBox(message = "Server disconnected")
            self.disconnect()
        else:
            self.statusLabel["text"] = reply

    def find(self):
        """Looks up a person's phone number."""
        name = self.prompterBox(title = "Find",
                                promptString = "Enter a name:").strip()
        if name == "":
            return
        if "|" in name:
            self.messageBox(message = "Names cannot contain '|'.")
            return
        self.sendRequest("FIND|" + name)

    def add(self):
        """Adds a name and number to the phone book."""
        name = self.prompterBox(title = "Add",
                                promptString = "Enter a name:").strip()
        if name == "":
            return
        number = self.prompterBox(title = "Add",
                                  promptString = "Enter " + name + \
                                  "'s number:").strip()
        if number == "":
            return
        if "|" in name or "|" in number:
            self.messageBox(message = "Entries cannot contain '|'.")
            return
        self.sendRequest("ADD|" + name + "|" + number)

    def connect(self):
        """Connects to the phone book server."""
        try:
            self.server = socket(AF_INET, SOCK_STREAM)
            self.server.connect(ADDRESS)
        except OSError:
            self.messageBox(message = "Could not connect to the server.")
            return
        self.statusLabel["text"] = decode(self.server.recv(BUFSIZE), CODE)
        self.connectBtn["text"] = "Disconnect"
        self.connectBtn["command"] = self.disconnect
        self.findBtn["state"] = "normal"
        self.addBtn["state"] = "normal"

    def disconnect(self):
        """Ends the session with the phone book server."""
        self.server.close()
        self.statusLabel["text"] = "Want to connect?"
        self.connectBtn["text"] = "Connect"
        self.connectBtn["command"] = self.connect
        self.findBtn["state"] = "disabled"
        self.addBtn["state"] = "disabled"

def main():
    """Instantiate and pop up the window."""
    PhoneBookClient().mainloop()

if __name__ == "__main__":
    main()
