"""
File: threadsafetranscript.py
Programming Exercise 12.10

This module defines a thread-safe Transcript class.
"""

from transcript import Transcript
from sharedcell import SharedCell


class ThreadSafeTranscript(SharedCell):
    """This class represents a thread-safe transcript."""

    def __init__(self):
        """Wrap a new transcript in a shared cell for
        thread-safety."""
        SharedCell.__init__(self, Transcript())

    def __str__(self):
        """Returns the string rep of the transcript."""
        return self.read(lambda transcript: str(transcript))
