import os
from src.tokenizer.simple_tokenizer_v1 import SimpleTokenizerV1


class TestSimpleTokenizerV1:

    def test_tokenize(self):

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
