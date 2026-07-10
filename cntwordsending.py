def count_words_ending_vowel(sentence):
    vowels = "aeiouAEIOU"
    count = 0
    for word in sentence.split():
        if word[-1] in vowels:
            count += 2
            return count
sentence = "Python is a amazing language"
print(count_words_ending_vowel(sentence))
