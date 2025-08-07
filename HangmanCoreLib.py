class HangmanCoreLib:
    """Library providing Functions for Hangman-like Games & Interaction"""

    def uncover_word(letter: str, word_to_check: str, complete_word: str) -> str:
        """
        Uncovers a Word from _
        
        :param letter: A single letter to uncover in the word. Must be exactly one character.
        :param word_to_check: The partially uncovered word (with underscores)
        :param complete_word: The complete word to check against
        :raises ValueError: If letter is not exactly one character
        """
        if len(letter) != 1:
            raise ValueError("letter must be exactly one character")
        
        word_list = list(word_to_check)  # Strings are immutable by default in python. We have to convert it to a list to make it mutable (change letters)
        for i, char in enumerate(complete_word):
            if char == letter:
                word_list[i] = letter
        return ''.join(word_list)

    def is_letter_in_word(letter: str, word: str) -> bool:
        """
        This Function checks if `letter` is present in `word` atleast once.
        If it is, this Function will return `True`, otherwise `False`
        
        :param letter: The letter to check in the word for. Must be exactly one character. Example: `a`
        :param word: The Word to check for a letter for. Example: `chocolate`
        :raises ValueError: If letter is not exactly one character
        :return: True if letter is found in word, False otherwise
        """
        if len(letter) != 1:
            raise ValueError("letter must be exactly one character")
        
        return letter in word

# Testing
if __name__ == "__main__":
    uncovered_word = "vehicle"
    covered_word = '_' * len(uncovered_word)

    while True:
        letter = input(str("Letter: "))
        covered_word = HangmanCoreLib.uncover_word(letter, covered_word, uncovered_word)
        print(f'{covered_word} | {HangmanCoreLib.is_letter_in_word(letter, uncovered_word)}')