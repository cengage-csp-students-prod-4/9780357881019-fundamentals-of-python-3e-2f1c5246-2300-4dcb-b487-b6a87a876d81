"""
File: pcsharedcell.py
Programming Exercise 12.9

Resource for shared data synchonization for the producer-consumer
problem. Guarantees that a writer finishes writing before a reader
and conversely. Only the writer can access the data at startup.
"""

from threading import Condition
from sharedcell import SharedCell


class PCSharedCell(SharedCell):
    """Shared data that sequences reading before writing."""

    def __init__(self, data):
        """Can produce but not consume at startup."""
        SharedCell.__init__(self, data)
        self.writeable = True
        self.condition = Condition()

    def beginRead(self):
        """Waits until the producer has written new data."""
        self.condition.acquire()
        while self.writeable:
            self.condition.wait()

    def endRead(self):
        """Lets the producer know it can write again."""
        self.writeable = True
        self.condition.notify()
        self.condition.release()

    def beginWrite(self):
        """Waits until the consumer has read the last data."""
        self.condition.acquire()
        while not self.writeable:
            self.condition.wait()

    def endWrite(self):
        """Lets the consumer know there is new data to read."""
        self.writeable = False
        self.condition.notify()
        self.condition.release()
