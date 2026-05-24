class Deque:

    def __init__(self):
        self.items = []

    def add_front(self, item):
        self.items.insert(0, item)

    def add_rear(self, item):
        self.items.append(item)

    def remove_front(self):
        return self.items.pop(0)

    def remove_rear(self):
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0


def is_palindrome(phrase):

    deque = Deque()

    cleaned = ""

    for char in phrase:
        if char.isalnum():
            cleaned += char.lower()

    for char in cleaned:
        deque.add_rear(char)

    while len(deque.items) > 1:

        first = deque.remove_front()
        last = deque.remove_rear()

        if first != last:
            return False

    return True


phrase = input("Введіть фразу: ")

print(is_palindrome(phrase))