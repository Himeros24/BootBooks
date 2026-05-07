def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def get_word_count(book_text):
    word_count = len(book_text.split())
    return word_count

def get_char_count(book_text):
    char_count = {}
    for char in book_text.lower():
        if char.isalpha():
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    return char_count

def sort_on(dict):
    return dict["count"]

def sort_char_count(char_count):
    char_dicts = []
    for char in char_count:
        char_dicts.append({"char":char, "count": char_count[char]})
    char_dicts.sort(reverse=True, key=sort_on)
    return char_dicts