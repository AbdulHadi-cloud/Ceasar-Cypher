
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']
class Decode:

    def __init__(self):
        pass

    def decode(self, text , key ):
        decoded_sentence = ""
        letters = list(text)
        for i in letters:
            if i == " " :
                decoded_sentence = decoded_sentence + " "
            else:
                position = alphabet.index(i)
                decoded_letter_index = (position - key) % 26
                decoded_sentence +=alphabet[decoded_letter_index]


        print(f"The decrypted sentence is '{decoded_sentence}'.")
