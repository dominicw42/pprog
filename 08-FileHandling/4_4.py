import re
text = input('Enter text: ')
print('Number of vowels:', len(re.findall(r'[aeiouyAEIOUY]', text)))
