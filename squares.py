def square_name(index):
    letter = chr((index % 8) + ord("a"))
    rank = (index // 8) + 1
    return letter + str(rank)

def square_index(name):
    file = ord(name[0]) - ord("a")
    rank = int(name[1]) - 1
    return rank * 8 + file

print(square_index("e4"))
print(square_name(28))