class Palindrome:
    def __init__(self, sample_input):
        self.sample_input = sample_input

    def palin(self):
        reversed_word = self.sample_input[::-1]

        if self.sample_input == reversed_word:
            print("The string is a palindrome.")
        else:
            print("The string is not a palindrome.")


def main():
    sample_input = input("Enter a word: ")

    word = Palindrome(sample_input)
    word.palin()


if __name__ == "__main__":
    main()
