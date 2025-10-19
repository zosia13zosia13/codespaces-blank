def get_book_text(filepath):
    with open(filepath, "r") as f:
        text = f.read()
        print(text)

def main():
    filepath = "books/frankenstein.txt"
    get_book_text(filepath)

if __name__ == "__main__":
    main()

