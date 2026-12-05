"""
Practice string methods, loops, conditions, lists, and sets.

Ask the user for a sentence.

Analyze:

    Character count (excluding spaces)
    Word count
    Unique words (set)
    Longest word

"""

user_sentence = input("Enter a sentence: ")
# Character count (excluding spaces)
character_count = len(user_sentence.replace(" ", ""))

# Word List and word count
word_list = user_sentence.split()
word_count = len(word_list)

# Unique words (set)
unique_words = set(word_list)
# Longest word
longest_word = max(word_list, key=len)

# Print the analysis results

# Print the character count (excluding spaces)
print(f"Character count (excluding spaces): {character_count}")
# Print the word count
print(f"Word count: {word_count}")
# Print the unique words
print(f"Unique words: {unique_words}")
# Print the longest word
print(f"Longest word: {longest_word}")