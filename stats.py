

def count_words(file_text: str):
    num_words = len(file_text.split())
    print(f"{num_words} words found in the document")

def count_characters(file_text: str):
    file_text = file_text.lower()
    count_dictionary = dict()
    for letter in file_text:
        if letter in [' ', '\n']:
            continue
        if letter not in count_dictionary:
            count_dictionary[letter] = 1
        else:
            count_dictionary[letter] += 1

    return count_dictionary

def print_report(count_dictionary: dict):
    start ="""
        ============ BOOKBOT ============\n
        Analyzing book found at books/frankenstein.txt...\n
        ----------- Word Count ----------\n
        Found 75767 total words\n
        --------- Character Count -------\n
        """
    _list = list(count_dictionary.keys())
    _list.sort(reverse=True, key=lambda x: count_dictionary[x])

    mid = ""
    for key in _list:
        if key.isalpha():
            value = count_dictionary[key]
            mid += f"{key}: {value}\n"
            print(key,":", value)

    end = "============= END ==============="

    return start + mid + end

