import re

text = "Hello, world. This, is a test."

# \s matches any whitespace character (space, tab, newline, etc.)
result = re.split(r'(\s)', text)

print(result)
