import sys

from stats import get_book_text
from stats import get_word_count
from stats import get_char_count
from stats import sort_char_count

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    word_count = get_word_count(book_text)
    char_count = get_char_count(book_text)
    sorted_char_count = sort_char_count(char_count)
    print("============ BOOKBOT ============")
    print(f"Scanning book located at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char in sorted_char_count:
        print(f"{char['char']}: {char['count']}")
    print("============= END ===============")

main()
