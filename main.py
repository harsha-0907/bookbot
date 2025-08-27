import sys
from stats import count_words, count_characters, print_report

def get_book_text(filePath: str):
    with open(filePath, 'r') as file:
        return file.read()

def main(filePath: str):
    data = get_book_text(filePath)
    # print(data)
    count_words(data)
    number_of_words = count_characters(data)
    print(number_of_words)
    report = print_report(number_of_words)
    print(report)

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filePath = sys.argv[1]
main(filePath)