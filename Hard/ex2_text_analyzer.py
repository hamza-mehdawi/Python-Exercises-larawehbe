"""Exercise 2 - Text analyzer: count words"""
import string


def count_words(text):
    counts = {}
    for w in text.lower().split():
        w = w.strip(string.punctuation)
        if w:
            counts[w] = counts.get(w, 0) + 1
    return counts



if __name__ == "__main__":
    text = input("Enter a sentence: ")
    print("Count Words :", count_words(text))
