import random

class Doctor(object):
    hedges = ("Go on.",
            "And what do you think about this?",
            "I would like to hear more about that.")

    qualifiers = ("You seem to think that ",
                "Did I just hear you say that ",
                "Why do you believe that ")

    replacements = {"I":"you", "me":"you", "my":"your", "am":"are",
                    "i":"you", "we":"you", "us":"you", "mine":"yours"}
    
    def greeting(self):
        return "Hello, how can I help you today?"
    
    def farewell(self):
        return "Have a nice day!"
    
    def reply(self, sentence):
        """Implements two different reply strategies."""
        probability = random.randint(1, 4)
        if probability == 1:
            return random.choice(self.hedges)
        else:
            return random.choice(self.qualifiers) + self.changePerson(sentence) + "?"

    def changePerson(self, sentence):
        """Replaces first person pronouns with second person
        pronouns."""
        words = sentence.split()
        replyWords = []
        for word in words:
            replyWords.append(self.replacements.get(word, word))
        return " ".join(replyWords)
    
def main():
    doctor = Doctor()
    print(doctor.greeting())
    while True:
        patientRespone = input("> ")
        if patientRespone.lower() == "quit":
            print(doctor.farewell())
            break
        else:
            print(doctor.reply(patientRespone))
        

if __name__ == "__main__":
    main()