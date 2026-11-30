"""
File: student.py
Resources to manage a student's name and test scores.
"""

class Student(object):
    """Represents a student."""

    def __init__(self, name, number):
        """Constructor creates a Student with the given
        name and number of scores and sets all scores
        to 0."""
        self.name = name
        self.scores = []
        for _ in range(number):
            self.scores.append(0)

    def getName(self):
        """Returns the student's name."""
        return self.name

    def setScore(self, i, score):
        """Resets the ith score, counting from 1."""
        self.scores[i - 1] = score

    def getScore(self, i):
        """Returns the ith score, counting from 1."""
        return self.scores[i - 1]

    def getAverageScore(self):
        """Returns the average score."""
        return sum(self.scores) / len(self.scores)

    def getHighScore(self):
        """Returns the highest score."""
        return max(self.scores)

    def __eq__(self, other):
        """Returns True/False whether two Student 
        objects are equal"""
        if self is other:
            return True
        elif type(self) != type(other):
            return False
        else:
            return self.name == other.name

    def __lt__(self, other):
        """Returns True/False whether the first Student
        object is Less Than another Student object"""
        return self.name < other.name

    def __ge__(self, other):
        """Returns True/False whether the first Student
        object is Greater Than or Equal To another Student
        object"""
        return self.name >= other.name

    def __str__(self):
        """Returns the string representation of the
        student."""
        return "Name: " + self.name + "\nScores: " + \
               ", ".join(map(str, self.scores))


def main():
    ben = Student("Ben", 9)
    ben1 = Student("Ben", 5)
    daisy = Student("Daisy", 7)

    print("False:", ben == daisy)
    print("True:", ben == ben1)
    print("True:", ben < daisy)
    print("False:", ben != ben1)
    print("True:", ben < daisy)
    print("True:", daisy >= ben)
    print("True:", ben >= ben1)
    print("True:", ben != daisy)
    print("True:", daisy > ben)
    print("True:", ben <= daisy)

if __name__ == "__main__":
    main()