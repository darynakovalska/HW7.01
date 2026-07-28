def num_characters():
    """Рахує повторення кожної букви у слові."""

    word = input("Введіть слово: ").lower()
    letters_count = {}

    for letter in word:
        if letter in letters_count:
            letters_count[letter] += 1
        else:
            letters_count[letter] = 1

    for letter in letters_count:
        if letters_count[letter] >= 1:
            print(letter, "—", letters_count[letter], "рази")


num_characters()