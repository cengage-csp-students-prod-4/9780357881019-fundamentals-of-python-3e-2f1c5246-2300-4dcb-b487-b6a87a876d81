"""
File: crapsgui.py

This module visualizes the game of craps and makes it
into a gui app.
"""

from breezypythongui import EasyFrame
from tkinter import PhotoImage
from craps import Player

class CrapsGUI(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title = "Craps Game")
        
        # img panel
        self.imgPanel = self.addPanel(row = 0, column = 0)
        self.die1Label = self.imgPanel.addLabel(
            text = "",
            row = 0,
            column = 0
        )
        self.die2Label = self.imgPanel.addLabel(
            text = "",
            row = 0,
            column = 1
        )
        
        # info panel
        self.infoPanel = self.addPanel(row = 1, column = 0)
        self.infoField = self.infoPanel.addTextArea(
            text = 'Click "New game"',
            row = 0,
            column = 0,
            width = 20,
            height = 4
        )
        
        # button panel
        self.buttonPanel = self.addPanel(row = 2, column = 0)
        self.rollButton = self.buttonPanel.addButton(
            text = "Roll",
            row = 0,
            column = 0,
            command = self.rollCmd,
            state = "disabled"
        )
        self.buttonPanel.addButton(
            text = "New game",
            row = 0,
            column = 1,
            command = self.ngCmd
        )
    
    def setDieImgs(self, d1, d2):
        self.pic1 = PhotoImage(file = "DICE/" + str(d1) + ".gif")
        self.pic2 = PhotoImage(file = "DICE/" + str(d2) + ".gif")
        self.die1Label["image"] = self.pic1
        self.die2Label["image"] = self.pic2
        
    def rollCmd(self):
        (d1, d2) = self.player.rollDice()
        self.setDieImgs(d1, d2)
        self.infoField.appendText("Total = " + str(d1+d2) + "\n")
        if self.player.isWinner():
            self.infoField.appendText("You win!")
            self.rollButton["state"] = "disabled"
        elif self.player.isLoser():
            self.infoField.appendText("You lose!")
            self.rollButton["state"] = "disabled"
    
    def ngCmd(self):
        self.infoField.setText("")
        self.die1Label["image"] = ""
        self.die2Label["image"] = ""
        self.rollButton["state"] = "normal"
        self.player = Player()
        


def main():
    CrapsGUI().mainloop()
    
if __name__ == "__main__":
    main()