import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "What is the capital of India?"

tokens = encoding.encode(text)

print("Original text:", text)
print("Token IDs:", tokens)
print("Token IDs:", tokens)
print("Total tokens:", len(tokens))

for token in tokens:
    print(token, encoding.decode([token]))