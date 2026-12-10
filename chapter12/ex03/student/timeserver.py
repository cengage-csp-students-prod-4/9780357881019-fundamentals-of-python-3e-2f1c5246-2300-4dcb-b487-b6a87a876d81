"""
File: timeserver.py
Programming Exercise 12.3

Server for providing the day and time.  Uses client
handlers to handle clients' requests.  Runs on its own
thread so the user can shut it down by pressing enter.
"""

from socket import *
from threading import Thread
from timeclienthandler import TimeClientHandler

HOST = "localhost"
PORT = 6000
ADDRESS = (HOST, PORT)


class TimeServer(Thread):
    """Runs the day/time server on a separate thread."""

    def __init__(self):
        Thread.__init__(self)
        self.running = True
        self.server = socket(AF_INET, SOCK_STREAM)
        self.server.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
        self.server.bind(ADDRESS)
        self.server.listen(5)
        # Wake up from accept every second to check whether to quit
        self.server.settimeout(1)

    def run(self):
        """Waits for connections from clients and hands
        sockets off to client handlers until told to quit."""
        print("Waiting for connection . . .")
        while self.running:
            try:
                client, address = self.server.accept()
            except timeout:
                continue
            except OSError:
                break
            print("... connected from:", address)
            handler = TimeClientHandler(client)
            handler.start()
            print("Waiting for connection . . .")
        self.server.close()

    def quit(self):
        """Signals the server to stop and waits for it to finish."""
        self.running = False
        self.join()

    def main(self):
        """Starts the server and shuts it down when the user presses enter."""
        print("Press enter to shut the server down.")
        self.start()
        input()
        print("Server shutting down.")
        self.quit()


if __name__ == "__main__":
    TimeServer().main()
