def amount(text):
    book = text.split()
    return len(book)

def chara(text):
    count = {}
    for char in text.lower():
        count[char] = count.get(char, 0) + 1
    return count

def sort_on(items):
    return items["num"]

def sorted_chars(char_counts):
    task = []
    for char in char_counts:
        ordering = {"char": char, "num": char_counts[char]}
        task.append(ordering)
    task.sort(reverse=True, key=sort_on)
    return task