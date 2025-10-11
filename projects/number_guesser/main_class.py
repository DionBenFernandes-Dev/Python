import random

class NumberGuesser:
    
    user_number: int = None
    random_number: int = None

    def get_user_number(self):
        self.user_number = int(input("Enter the number between 1-10 to check if you have guessed the right number: "))

    def get_random_number(self):
        return random.randint(1,10)

    def display_result(self):
        self.random_number = self.get_random_number()
        if self.user_number == self.random_number:
            print("You have guessed the right number:", self.random_number)
        else:
            print("you have guessed the wrong number, the guessed number is", self.random_number)

def main():
    a = NumberGuesser()
    a.get_user_number()
    a.display_result()

if __name__ == "__main__":
    main()

