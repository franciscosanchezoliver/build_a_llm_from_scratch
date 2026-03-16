import re

text = "Hello, world. This, is a test."

# \s matches any whitespace character (space, tab, newline, etc.)
# [,.] matches either a comma or a period
result = re.split(r'([,.]|\s)', text)

print(result)
