"""
File: sharedcell.py
Programming Exercise 12.10

Resource for shared data synchonization for the readers and writers
problem. Guarantees that a writer finishes writing before readers can
read and other writers can write. Also supports concurrent reading.
"""

from threading import Condition


class SharedCell(object):
    """Synchronizes readers and writers around shared data,
    to support concurrent reading and safe writing."""

    def __init__(self, data):
        """Sets up the conditions and count of active readers."""
        self.data = data
        self.writing = False
        self.readerCount = 0
        self.okToRead = Condition()
        self.okToWrite = Condition()

    def beginRead(self):
        """Waits while a writer is writing, then adds a reader."""
        self.okToRead.acquire()
        while self.writing:
            self.okToRead.wait()
        self.readerCount += 1
        self.okToRead.release()

    def endRead(self):
        """Removes a reader and wakes up a writer
        if there are no readers left."""
        self.okToRead.acquire()
        self.readerCount -= 1
        noReaders = self.readerCount == 0
        self.okToRead.release()
        if noReaders:
            self.okToWrite.acquire()
            self.okToWrite.notify()
            self.okToWrite.release()

    def beginWrite(self):
        """Waits until nobody is reading or writing."""
        self.okToWrite.acquire()
        self.okToRead.acquire()
        while self.writing or self.readerCount != 0:
            self.okToRead.release()
            self.okToWrite.wait()
            self.okToRead.acquire()
        self.writing = True
        self.okToRead.release()
        self.okToWrite.release()

    def endWrite(self):
        """Lets the waiting readers and writers go again."""
        self.okToWrite.acquire()
        self.okToRead.acquire()
        self.writing = False
        self.okToRead.notify_all()
        self.okToWrite.notify()
        self.okToRead.release()
        self.okToWrite.release()

    def read(self, readerFunction):
        """Observes the data in the shared cell."""
        self.beginRead()
        result = readerFunction(self.data)
        self.endRead()
        return result

    def write(self, writerFunction):
        """Modifies the data in the shared cell."""
        self.beginWrite()
        result = writerFunction(self.data)
        self.endWrite()
        return result

    def add(self, item):
        """Adds item to the data in the shared cell."""
        return self.write(lambda data: data.add(item))
