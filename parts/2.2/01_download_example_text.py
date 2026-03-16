import urllib.request
import sys
import os
from pathlib import Path

url = ("https://raw.githubusercontent.com/rasbt/"
       "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
       "the-verdict.txt")


filepath = "the-verdict.txt"
output_dir = Path(__file__).parent
filepath = os.path.join(output_dir, filepath)

print(f"Downloading file from internet: [{url}]")
urllib.request.urlretrieve(url, filepath)
print(f"File downloaded and saved to: [{filepath}]")
