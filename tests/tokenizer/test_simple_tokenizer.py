import os
from src.tokenizer.simple_tokenizer_v1 import SimpleTokenizerV1
from src.tokenizer.simple_tokenizer_v2 import SimpleTokenizerV2


class TestSimpleTokenizerV1:

    def test_tokenizer_v1(self):

        # Read the example text
        source_text_file = os.path.join(
            os.getcwd(),
            "data",
            "the-verdict.txt"
        )

        raw_text = ""
        with open(source_text_file) as f:
            raw_text = f.read()

        simple_tokenizer = SimpleTokenizerV1()

        simple_tokenizer.train(raw_text=raw_text)

        raw_text_encoded = simple_tokenizer.encode()
        text_from_encoded = simple_tokenizer.decode(raw_text_encoded)

        # Now we can use our trained tokenizer to encode/decode another text
        another_text = "It's the last he painted, you know, Mrs. Gisburn said with pardonable pride."
        text_encoded = simple_tokenizer.encode(raw_text=another_text)
        text_decoded = simple_tokenizer.decode(text_encoded)
        print(text_decoded)

    def test_tokenizer_v2(self):

        # Read the example text
        source_text_file = os.path.join(
            os.getcwd(),
            "data",
            "the-verdict.txt"
        )

        raw_text = ""
        with open(source_text_file) as f:
            raw_text = f.read()

        simple_tokenizer = SimpleTokenizerV2()

        simple_tokenizer.train(raw_text=raw_text)

        raw_text_encoded = simple_tokenizer.encode()
        text_from_encoded = simple_tokenizer.decode(raw_text_encoded)

        # Now we can use our trained tokenizer to encode/decode another text
        another_text = "It's the last he painted, you know, Mrs. Gisburn said with pardonable pride."
        text_encoded = simple_tokenizer.encode(raw_text=another_text)
        text_decoded = simple_tokenizer.decode(text_encoded)
        print(text_decoded)

        text1 = "Hello, do you like tea?"
        text1_encoded = simple_tokenizer.encode(raw_text=text1)

        text2 = "In the sunlit terraces of the palace."
        text2_encoded = simple_tokenizer.encode(raw_text=text2)
        print("")

        text1_decoded = simple_tokenizer.decode(text1_encoded)
        text2_decoded = simple_tokenizer.decode(text2_encoded)

        print(text1_decoded)
        print(text2_decoded)

        # Lets concatenate both encoded texts
        concatenated_encoded = " <|endoftext|> ".join([text1, text2])

        concatenated_text_encoded = simple_tokenizer.encode(
            concatenated_encoded
        )
        print(concatenated_text_encoded)

        decoded_text = simple_tokenizer.decode(concatenated_text_encoded)
        print(decoded_text)
