"""
File: doctorclienthandler.py
Client handler for providing non-directive psychotherapy.
Tracks patients by name: each patient's Doctor object
(with its history) is saved in a pickled file [patient name].dat.
"""

import os.path
import pickle
from codecs import decode
from threading import Thread
from doctor import Doctor

BUFSIZE = 1024
CODE = "ascii"

class DoctorClientHandler(Thread):
    """Handles a session between a doctor and a patient."""
    def __init__(self, client):
        Thread.__init__(self)
        self.client = client

    def run(self):
        # The client sends the patient's name first
        name = decode(self.client.recv(BUFSIZE), CODE).strip()
        if not name:
            self.client.close()
            return
        self.fileName = name + ".dat"
        if os.path.exists(self.fileName):
            # Returning patient: load the saved Doctor and history
            with open(self.fileName, "rb") as fileObj:
                self.dr = pickle.load(fileObj)
        else:
            # First visit: brand-new Doctor for this patient
            self.dr = Doctor(name)
        self.client.send(bytes(self.dr.greeting(), CODE))
        while True:
            message = decode(self.client.recv(BUFSIZE), CODE)
            if not message:
                print("Client disconnected")
                self.client.close()
                # Save the Doctor (and the patient's history)
                with open(self.fileName, "wb") as fileObj:
                    pickle.dump(self.dr, fileObj)
                break
            else:
                self.client.send(bytes(self.dr.reply(message), CODE))
