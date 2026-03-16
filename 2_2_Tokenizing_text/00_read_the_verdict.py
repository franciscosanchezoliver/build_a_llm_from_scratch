import os
import re

source_text_file = os.path.join(
    os.getcwd(),
    "data",
    "the-verdict.txt"
)
with open(source_text_file) as f:
    raw_text = f.read()

number_of_characters = len(raw_text)
show_first_x_characters = 100
print(
    f"Raw text: number of characters: {number_of_characters}. "
    f"Example: {raw_text[:show_first_x_characters]}..."
)

# Preprocess the entire text
tokens = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)

# Remove empty tokens and tokens that contain only whitespace characters
tokens = [item.strip() for item in tokens if item.strip()]

print(f"Tokens: {tokens}")

# Now to have to create a map from tokens to integers
# For this, we have to make sure that all tokens are unique
unique_tokens = set(tokens)

# And order them alphabetically
unique_tokens = sorted(unique_tokens)

# This is our vocabulary. Each token is mapped to a unique integer, we create
# an auto incremental index.
vocabulary = {
    token: index for index, token in enumerate(unique_tokens)
}

print(f"Vocabulary size: {len(vocabulary)}")
print(f"Vocabulary:{vocabulary}")

# With this new vocabulary, we can encode the entire text as a sequence of
# integers. Let's see an example:
sentence = "I can't do this."

encoded_sentence = []

for each_word in re.split(r'([,.:;?_!"()\']|--|\s)', sentence):
    each_word = each_word.strip()
    if each_word:
        encoded_sentence.append(vocabulary[each_word])

print("Example sentence:", sentence, " -> Ecoded as: ", encoded_sentence)

encoded_raw_text = []
# And of course, as we vocabulary is built from the entire training set, it
# can be applied to the training set itself
for each_word in re.split(r'([,.:;?_!"()\']|--|\s)', raw_text):
    each_word = each_word.strip()
    if each_word:
        encoded_raw_text.append(vocabulary[each_word])

print("Raw text encoded:", raw_text[:30],
      " -> Ecoded as: ", encoded_sentence[:30])
