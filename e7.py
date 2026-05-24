class PhoneBook:

    def __init__(self):
        self.size = 10
        self.count = 0
        self.table = [[] for i in range(self.size)]

    def hash_function(self, key):
        total = 0

        for char in key:
            total += ord(char)

        return total % self.size

    def add(self, name, phone):

        index = self.hash_function(name)

        bucket = self.table[index]

        for item in bucket:
            if item[0] == name:
                item[1] = phone
                return

        bucket.append([name, phone])

        self.count += 1

        if self.count / self.size > 0.75:
            self.resize()

    def get(self, name):

        index = self.hash_function(name)

        bucket = self.table[index]

        for item in bucket:
            if item[0] == name:
                return item[1]

        return "Контакт не знайдено"

    def remove(self, name):

        index = self.hash_function(name)

        bucket = self.table[index]

        for item in bucket:
            if item[0] == name:
                bucket.remove(item)
                self.count -= 1
                return

    def contains(self, name):
        return self.get(name) != "Контакт не знайдено"

    def length(self):
        return self.count

    def resize(self):

        old_table = self.table

        self.size = self.size * 2

        self.table = [[] for i in range(self.size)]

        self.count = 0

        for bucket in old_table:
            for item in bucket:
                self.add(item[0], item[1])


phonebook = PhoneBook()

phonebook.add("Іван", "123456")
phonebook.add("Марія", "987654")

print(phonebook.get("Іван"))

phonebook.remove("Іван")

print(phonebook.contains("Іван"))

print(phonebook.length())