
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']
class Encode:

    def __init__(self):
        pass

    def encode(self, text , key ):
        encoded_sentence = ""
        letters = list(text)
        for i in letters:
            if i == " " :
                encoded_sentence = encoded_sentence + " "
            else:
                position = alphabet.index(i)
                encoded_letter_index = (position + key) % 26
                encoded_sentence +=alphabet[encoded_letter_index]


        print(f"The encrypted sentence is '{encoded_sentence}'.")
