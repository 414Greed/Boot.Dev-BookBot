import os
import sys
from stats import get_num_words
from stats import get_num_characters
from stats import sorted_character_counts

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    num_words = get_num_words()
    num_characters = get_num_characters()

    sorted_chars = sorted_character_counts(
        num_characters[0] | num_characters[1]
    )

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at: {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("-------- Character Count --------")
    for char in sorted_chars:
        print(f"{char}: {sorted_chars[char]}")

    print("============= END ===============")

if __name__ == "__main__":
    main()
   
#python3 main.py books/

