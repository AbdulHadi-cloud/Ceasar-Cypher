import encode
import decode

encode = encode.Encode()
decode = decode.Decode()

x= True
while x:

    command= input ("do you want to encrypt , decrypt or quit  ").lower().strip()


    if command == "encrypt":
        input_text = input("what do you want to encrypt? ").lower().strip()
        input_key = int(input("what is your encrypt key? "))
        encode.encode(input_text,input_key)
    elif command == "decrypt":
        input_text = str(input("what do you want to decrypt? ").lower()).strip()
        input_key = int(input("what is your encrypt key? "))
        decode.decode(input_text,input_key)
    elif command == "quit":
        exit()
    else:
        print("command not valid please try again")











