"""
File: cardsgui.py

Module for playing cards, with classes Card and Deck
as a gui application
""" 

from breezypythongui import EasyFrame
from tkinter import PhotoImage
from cards import Card, Deck

class CardDeck(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title = "Cards Demo")
        self.deck = None
        
        # card label
        self.cardLabel = self.addLabel(
            text = "",
            row = 0,
            column = 0,
            columnspan = 3,
            sticky = "NSEW"
        )
        
        # card name label
        self.nameLabel = self.addLabel(
            text = 'Click "New deck" to get started!',
            row = 1,
            column = 0,
            columnspan = 3,
            sticky = "NSEW"
        )
        
        # panels
        self.dealPanel = self.addPanel(row = 2, column = 0)
        self.shufflePanel = self.addPanel(row = 2, column = 1)
        self.newDeckPanel = self.addPanel(row = 2, column = 2)
        
        # buttons
        self.dealButton = self.dealPanel.addButton(text = "Deal",
                                                   row = 0,
                                                   column = 0,
                                                   command = self.dealCmd)
        self.shuffleButton = self.shufflePanel.addButton(text = "Shuffle",
                                                         row = 0,
                                                         column = 0,
                                                         command = self.shuffleCmd)
        self.newDeckPanel.addButton(text = "New deck",
                                    row = 0,
                                    column = 0,
                                    command = self.newDeckCmd)
        
    def getCardImg(self, card):
        imgSuit = {"Spades":"s", "Diamonds":"d",
                   "Hearts":"h", "Clubs":"c"}
        faceup = card.faceup
        suit = card.suit
        rank = card.rank        
        shortSuit = imgSuit.get(suit)
        
        if faceup:
            cardString = str(rank) + str(shortSuit)
        elif not faceup:
            cardString = "b"
        self.cardImg = PhotoImage(file = "DECK/" + cardString + ".gif") # type: ignore
        return self.cardImg
        
    def dealCmd(self):
        if self.deck == None:
            self.nameLabel["text"] = "There is no deck to deal, make a new one"
        else:
            if len(self.deck) == 0:
                self.cardLabel["image"] = ""
                self.nameLabel["text"] = "The deck is empty, make a new one"
            else:
                self.currentCard = self.deck.deal()
                self.currentCard.turn() # type: ignore
                self.nameLabel["text"] = self.currentCard
                self.cardLabel["image"] = self.getCardImg(self.currentCard)

    def shuffleCmd(self):
        if self.deck == None:
            self.nameLabel["text"] = "There is no deck to shuffle, make a new one"
        else:
            self.deck.shuffle()
            self.nameLabel["text"] = "Deck shuffled!"
    
    def newDeckCmd(self):
        self.deck = Deck()
        self.nameLabel["text"] = "Deal!"
        self.facedown = PhotoImage(file = "DECK/b.gif")
        self.cardLabel["image"] = self.facedown

        
def main():
    CardDeck().mainloop()
    
if __name__ == "__main__":
    main()