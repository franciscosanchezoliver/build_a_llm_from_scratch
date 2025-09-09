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

        simple_tokenizer = SimpleTokenizerV1(raw_text=raw_text)
        simple_tokenizer.encode()
        print("hi")
