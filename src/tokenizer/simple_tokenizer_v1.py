import re


class SimpleTokenizerV1:

    def __init__(
        self,
        raw_text: str
    ):
        # The tokenizer pattern used to split the text
        self.tokenizer_pattern = r'([,.:;?_!"()\']|--|\s)'

        # The vocabulary for the text
        self.vocabulary = None

        # Store the original text
        self.raw_text = raw_text

        # Encode / Decode Maps
        # A dictionary to map every token to an integer and viceversa
        self.str_to_int = {}
        # The map to go from integer to string
        self.int_to_str = {}

    def encode(self, raw_text: str = ""):
        """
        Encodes the text into a list of integers
        """
        # If no text is provided, use the original text
        if not raw_text:
            text = self.raw_text

        # Preprocess the entire text
        tokens = re.split(self.tokenizer_pattern, text)

        # Remove empty tokens and tokens that contain
        # only whitespace characters
        tokens = [item.strip() for item in tokens if item.strip()]

        # Now to have to create a map from tokens to integers
        # For this, we have to make sure that all tokens are unique
        unique_tokens = set(tokens)

        # This is our vocabulary. Each token is mapped to a unique integer, we create
        # an auto incremental index.
        self.vocabulary = {
            token: index for index, token in enumerate(unique_tokens)
        }

        # Returns the ids for each token
        ids = []
        for token in tokens:
            ids.append(self.str_to_int[token])

        return ids

    def decode(self, token_ids):

        # We recieve a list of token ids. We are going to concatenate
        # each token joining them with an space
        text = []

        for token_id in token_ids:
            text.append(self.int_to_str[token_id])
            text.append(" ")

        # Remove the spaces before punctuation
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)

        return text
