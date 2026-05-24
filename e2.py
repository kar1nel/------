def search_dictionary(dictionary, word):
    left = 0
    right = len(dictionary) - 1

    while left <= right:
        middle = (left + right) // 2

        current_word = dictionary[middle][0]

        if current_word == word:
            return dictionary[middle][1]

        elif current_word < word:
            left = middle + 1

        else:
            right = middle - 1

    return "Слово не знайдено"


dictionary = [
    ("apple", "яблуко"),
    ("book", "книга"),
    ("cat", "кіт"),
    ("dog", "собака")
]

word = input("Введіть слово: ")

result = search_dictionary(dictionary, word)

print(result)