"""
File: craps.py

This module studies and plays the game of craps.
"""

from die import Die


class Player(object):

    # A Player KNOWS: roll, rollsCount, atStartup, winner, loser, and currentPoint
    def __init__(self):
        """Has a pair of dice."""
        self.die1 = Die()
        self.die2 = Die()
        self.roll = ""
        self.rollsCount = 0
        self.atStartup = True
        self.winner = False
        self.loser = False
        self.currentPoint = 0

    def __str__(self):
        """Returns a string representation of the list of rolls."""
        return self.roll

    def rollDice(self):
        self.die1.roll()
        self.die2.roll()
        (v1, v2) = (self.die1.getValue(),
                    self.die2.getValue())
        total = v1 + v2
        self.roll = str((v1, v2)) + " total = " + str(total)
        self.rollsCount += 1

        if self.atStartup:
            if total in (7, 11):
                self.winner = True
            elif total in (2, 3, 12):
                self.loser = True
            self.atStartup = False
            self.currentPoint = total
        else:
            if total == self.currentPoint:
                self.winner = True
            elif total == 7:
                self.loser = True

        return (v1, v2)

    def getNumberOfRolls(self):
        """Returns the number of the rolls."""
        return self.rollsCount

    def isWinner(self):
        return self.winner

    def isLoser(self):
        return self.loser


def playOneGame():
    """Plays a single game and prints the results."""
    player = Player()
    while not player.isWinner() and not player.isLoser():
        player.rollDice()
        print(player)
    if player.isWinner():
        print("You win!")
    elif player.isLoser():
        print("You lose!")


def playManyGames(number):
    """Plays a number of games and prints statistics."""
    wins = 0
    losses = 0
    winRolls = 0
    lossRolls = 0
    for _ in range(number):
        player = Player()
        while not player.isWinner() and not player.isLoser():
            player.rollDice()
        rolls = player.getNumberOfRolls()
        if player.isWinner():
            wins += 1
            winRolls += rolls
        elif player.isLoser():
            losses += 1
            lossRolls += rolls
    print("The total number of wins is", wins)
    print("The total number of losses is", losses)
    print("The average number of rolls per win is %0.2f" %
          (winRolls / wins))
    print("The average number of rolls per loss is %0.2f" %
          (lossRolls / losses))
    print("The winning percentage is %0.3f" % (wins / number))


def main():
    """Plays a number of games and prints statistics."""
    playOneGame()
    number = int(input("Enter the number of games: "))
    playManyGames(number)


if __name__ == "__main__":
    main()
