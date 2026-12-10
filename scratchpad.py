from collections import Counter
def main():

    word1 = "hello"
    word2 = "olleh"

    counter1, counter2, = Counter(word1), Counter(word2)

    print(counter1)
    print(counter2)

    print(counter1 == counter2)

if __name__ == "__main__":
    main()