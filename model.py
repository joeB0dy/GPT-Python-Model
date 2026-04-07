import re
import torch
# Load dataset
with open('war_and_peace.txt', 'r', encoding='utf-8') as f:
    text = f.read()
    
# Let's inspect the length and first 200 characters of the text to understand its structure and content.

print("Length of dataset in characters:", len(text))
# Let's look at the first 200 characters
print("\nPreview of first 200 characters:")
print(text[:200])

# Extracting Unique Characters from Text Data

chars = sorted(list(set(text)))  # Convert set to list, then sort unique characters
vocab_size = len(chars)          # Calculate vocabulary size
print(' '.join(chars))           # Display unique characters
print('\nVocab_size is', vocab_size)  # Display vocabulary size