def word_count(sentence):

    words = sentence.lower().split()

    result = {}

    for word in words:
        result[word] = result.get(word, 0) + 1

    return result


print(word_count("the cat and the dog and the bird"))