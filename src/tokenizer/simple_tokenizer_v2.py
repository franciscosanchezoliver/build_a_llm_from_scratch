import re


class SimpleTokenizerV2:

    def __init__(
        self, tokenizer_pattern: str = r'([,.:;?_!"()\']|--|\s)'
    ):
        # The tokenizer pattern used to split the text
        self.tokenizer_pattern = tokenizer_pattern

        # The vocabulary for the text
        self.vocabulary = {}

        # Especial tokens
        self.special_tokens = [
            "<|endoftext|>",  # Identify the end of a text
            "<|unk|>",  # Identify unknown tokens
        ]

        # Store the original text
        self.raw_text = ""

        # Encode / Decode Maps
        # A dictionary to map every token to an integer and viceversa
        self.str_to_int = {}
        # The map to go from integer to string
        self.int_to_str = {}

    def _tokenize_text(self, text: str):
        """
        Tokenizes the text using the provided pattern
        """
        # Separate into tokens using the provided pattern
        tokens = re.split(self.tokenizer_pattern, text)

        # Remove empty tokens and tokens that contain
        # only whitespace characters
        tokens = [item.strip() for item in tokens if item.strip()]

        return tokens

    def train(self, raw_text: str):
        """
        Trains the tokenizer with the provided text
        """
        self.raw_text = raw_text

        tokens = self._tokenize_text(self.raw_text)

        # Add the especial tokens to the list of tokens
        tokens = tokens + self.special_tokens

        # Remove duplicates while preserving order
        tokens = set(tokens)

        # Creation of the vocabolary. We create a dictionary where each toke
        # corresponds to a unique integer, for this we can create an auto
        # incremental index.
        for autoincremental_index, each_token in enumerate(tokens):
            self.vocabulary[each_token] = autoincremental_index

        # Now we can keep 2 maps to go from string to integer and viceversa
        self.str_to_int = self.vocabulary

        # Reverse the dictionary, so now we have a map from integer to string
        self.int_to_str = {v: k for k, v in self.str_to_int.items()}

    def encode(self, raw_text: str = ""):
        """
        Encodes the text into a list of integers
        """
        # If no text is provided, use the original text
        if raw_text:
            self.raw_text = raw_text
            text = self.raw_text
        else:
            text = self.raw_text

        tokens = self._tokenize_text(text)

        # Now let's use this vocabulary to encode the entire text, this
        # As we already have the tokens, we just need to map each token
        encoded_text = []
        for each_token in tokens:

            # Search the token id in the vocabulary
            token_id = self.str_to_int.get(each_token, None)

            # If the token is not in the vocabulary, we use the unk token
            if not token_id:
                token_id = self.str_to_int.get("<|unk|>")

            encoded_text.append(token_id)

        return encoded_text

    def decode(self, encoded_text):

        # We recieve a list of token ids. We are going to concatenate
        # each token joining them with an space
        text = []

        for token_id in encoded_text:
            text.append(self.int_to_str[token_id])

        # To get the "original" text, we have to add a space between each token
        text = " ".join(text)

        # Replaces spaces before the specified punctuations
        text = re.sub(r'\s+([,.:;?!"()\'])', r'\1', text)

        return text
