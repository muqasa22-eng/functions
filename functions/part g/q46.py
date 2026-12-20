#G4
def word_count(sentence):
    words = sentence.lower().split()

    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


print(word_count("the cat and the dog and the bird"))