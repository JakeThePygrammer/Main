import string
import base64
import os
import ast
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.fernet import Fernet
from datetime import datetime

def ceaserencrypt(unecrypted = "", step = 0):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    encrypted = ""
    if step > 25:
        step = step % 26
    if step < -25:
        step = -step
        step = step % 26
        step = -step
    if unecrypted == "":
        print("No text to be encrypted!")
        return ""
    else:
        for a in unecrypted:
            if a.islower():
                index = lowercase.index(a)
                index += step
                if index < 0:
                    index += len(lowercase)
                if index >= len(lowercase):
                    index -= len(lowercase)
                indexletter = lowercase[index]
                encrypted = encrypted + indexletter
            elif a.isupper():
                index = uppercase.index(a)
                index += step
                if index < 0:
                    index += len(uppercase)
                if index >= len(uppercase):
                    index -= len(uppercase)
                indexletter = uppercase[index]
                encrypted = encrypted + indexletter
            elif a.isdigit():
                indexnum = int(a)
                indexnum += step
                indexnum = indexnum % 10
                encrypted = encrypted + str(indexnum)
            else:
                encrypted = encrypted + a
    return encrypted
def ceaserdecrypt(encrypted = "", step=0):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    decrypted = ""
    if step > 25:
        step = step % 26
    if step < -25:
        step = -step
        step = step % 26
        step = -step
    step = -step
    if encrypted == "":
        print("No text to be decrypted!")
        return ""
    else:
        for a in encrypted:
            if a.islower():
                index = lowercase.index(a)
                index += step
                if index < 0:
                    index += len(lowercase)
                if index >= len(lowercase):
                    index -= len(lowercase)
                indexletter = lowercase[index]
                decrypted = decrypted + indexletter
            elif a.isupper():
                index = uppercase.index(a)
                index += step
                if index < 0:
                    index += len(uppercase)
                if index >= len(uppercase):
                    index -= len(uppercase)
                indexletter = uppercase[index]
                decrypted = decrypted + indexletter
            elif a.isdigit():
                indexnum = int(a)
                indexnum += step
                indexnum = indexnum % 10
                decrypted = decrypted + str(indexnum)
            else:
                decrypted = decrypted + a
    return decrypted
def jakovencrypt(unecrypted = ""):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    encrypted = ""
    if unecrypted == "":
        print("No text to be encrypted!")
        return ""
    else:
        for a in unecrypted:
            if a.islower():
                index = lowercase.index(a) + 125
                index *= 3
                encrypted = encrypted + "/" + str(index)
            elif a.isupper():
                index = uppercase.index(a) + 250
                index *= 11
                encrypted = encrypted + "/" + str(index)
            elif a.isdigit():
                index = int(a) + 500
                index *= 12
                encrypted = encrypted + "/" + str(index)
            else:
                encrypted = encrypted + "/" + a
        return encrypted + '/'


def jakovdecrypt(encrypted=""):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    decrypted = ""
    if encrypted == "":
        print("No text to be decrypted!")
        return ""
    else:
        encrypted = encrypted.split("/")
        for a in encrypted:
            if a.isdigit():
                if int(a) >= 375 and int(a) <= 450:
                    index = int(a) // 3
                    index = index - 125
                    decrypted = decrypted + lowercase[index]
                elif int(a) >= 2750 and int(a) <= 3025:
                    index = int(a) // 11
                    index = index - 250
                    decrypted = decrypted + uppercase[index]
                elif int(a) >= 6000 and int(a) <= 6108:
                    index = int(a) // 12
                    index = index - 500
                    decrypted = decrypted + str(index)
                else:
                    decrypted = decrypted + a
            else:
                if a:
                    decrypted = decrypted + a
                else:
                    continue
    return decrypted

def ceaserdecryptbrute(encrypted = ""):
    results = []
    if encrypted == "":
        print("No text to decrypt!")
        return ""
    else:
        results.append("Positives : ")
        for index in range(0, 26):
            results.append(ceaserdecrypt(encrypted, index) + " - " + str(index))
        results.append("Negatives : ")
        for index in range(-26, 0):
            results.append(ceaserdecrypt(encrypted, index) + " - " + str(index))
    return results
def stepfinder(encrypted = "", decrypted = ""):
    if encrypted == "" or decrypted == "":
        print("No text inputted!")
        return ""
    else:
        for index in range(-25, 26):
            if ceaserdecrypt(encrypted, index) == decrypted:
                return index
        return "Not found!"
def algchooser(algchoice1 = ""):
    try:
        if algchoice1.lower() == "ft":
            abc = input("Would you like to encrypt(E) or decrypt(D) your data : ")
            if abc.lower() == "e":
                key = Fernet.generate_key()
                f = Fernet(key)
                data = input("Please enter your data : ")
                a = data.encode("utf-8")
                token = f.encrypt(a)
                return token, key
            elif abc.lower() == "d":
                data = input("Please enter your data : ").strip()
                key = input("Please enter your key : ").strip()
                f = Fernet(key.encode("utf-8"))
                return f.decrypt(data.encode("utf-8")).decode("utf-8")
            else:
                print("Please enter a valid option!")
                return ""
        if algchoice1.lower() == "sha":
            data = input("Please enter your data : ")
            return hashlib.sha256(data.encode()).hexdigest()
        if algchoice1.lower() == "cc":
            abc = input("Would you like to encrypt(E), decrypt(D), find a step(S) or brute force(B) your data : ")
            if abc.lower() == "e":
                data = input("Please enter your data : ")
                step = input("By how much would you like to move the letters/numbers : ")
                return ceaserencrypt(data, int(step))
            elif abc.lower() == "d":
                data = input("Please enter your data : ")
                step = input("By how much were the letters/numbers moved : ")
                return ceaserdecrypt(data, int(step))
            elif abc.lower() == "b":
                data = input("Please enter your data : ")
                return ceaserdecryptbrute(data)
            elif abc.lower() == "s":
                data1 = input("Please enter your encrypted data : ")
                data2 = input("Please enter your unencrypted data : ")
                return stepfinder(data1, data2)
            else:
                print("Please enter a valid option!")
                return ""
        elif algchoice1.lower() == "jakov":
            abc = input("Would you like to encrypt(E) or decrypt(D) your data : ")
            if abc.lower() == "e":
                data = input("Please enter your data : ")
                return jakovencrypt(data)
            elif abc.lower() == "d":
                data = input("Please enter your data : ")
                return jakovdecrypt(data)
            else:
                print("Please enter a valid option!")
                return ""
        elif algchoice1.lower() == "base":
            abc = input("Would you like to encrypt(E) or decrypt(D) your data : ")
            basechoice = input("Please enter which base algorithm to use(16,32,64,85) : ")
            if (abc.lower() == "e" or abc.lower() == "d") and (basechoice.lower() == "16" or basechoice.lower() == "32" or basechoice.lower() == "64" or basechoice.lower() == "85"):
                if abc.lower() == "e":
                    if basechoice.lower() == "16":
                        data = input("Please enter your data : ")
                        return base64.b16encode(data.encode("utf-8")).decode("ascii")
                    if basechoice.lower() == "32":
                        data = input("Please enter your data : ")
                        return base64.b32encode(data.encode("utf-8")).decode("ascii")
                    if basechoice.lower() == "64":
                        data = input("Please enter your data : ")
                        return base64.b64encode(data.encode("utf-8")).decode("ascii")
                    if basechoice.lower() == "85":
                        data = input("Please enter your data : ")
                        return base64.b85encode(data.encode("utf-8")).decode("ascii")
                if abc.lower() == "d":
                    if basechoice.lower() == "16":
                        data = input("Please enter your data : ")
                        return base64.b16decode(data.encode("ascii"), casefold=True).decode("utf-8")
                    if basechoice.lower() == "32":
                        data = input("Please enter your data : ")
                        return base64.b32decode(data.encode("ascii"), casefold=True).decode("utf-8")
                    if basechoice.lower() == "64":
                        data = input("Please enter your data : ")
                        return base64.b64decode(data.encode("ascii")).decode("utf-8")
                    if basechoice.lower() == "85":
                        data = input("Please enter your data : ")
                        return base64.b85decode(data.encode("ascii")).decode("utf-8")
            else:
                print("Please enter a valid option!")
                return ""
        elif algchoice1.lower() == "aes":
            endy = input("Would you like to encrypt(E) or decrypt(D) your data : ")
            if endy.lower() == "e":
                data = input("Please enter your data : ")
                key = AESGCM.generate_key(bit_length=256)
                aesgcm = AESGCM(key)
                nonce = os.urandom(12)
                databin = data.encode("utf-8")
                additional = None
                ciphertext = aesgcm.encrypt(nonce, databin, additional)
                return ciphertext, key, nonce
            if endy.lower() == "d":
                data = ast.literal_eval(input("Please enter your data in bytes : ").strip())
                key = ast.literal_eval(input("Please enter your key in bytes : ").strip())
                nonce = ast.literal_eval(input("Please enter your one-time secret in bytes : ").strip())
                aesgcm = AESGCM(key)
                additional = None
                decrypted = aesgcm.decrypt(nonce, data, additional)
                return decrypted.decode("utf-8")

        else:
            print("No choice selected!")
            return ""
    except Exception:
        print("Error! Try again.")
        return ""
def loop():
    datasave = input("Would you like your data to be saved in a text file?(Y/N) : ")

    if datasave == "Y" or datasave == "y":
        datapreference = True
    elif datasave == "N" or datasave == "n":
        datapreference = False
    else:
        datapreference = False


    algchoice1 = input("Encrypiton/encoding algorithm options : \nCeaser cipher(CC)\nJakov's algorithm(JAKOV)\nBase16-85(BASE)\nAES-GCM(AES)\nSHA-256(SHA)\nFernet(FT)\nInput your choice using the shortucts in brackets() : ")

    output = algchooser(algchoice1)
    if output != "Not found!" and output != "" and output != None:
        if algchoice1.lower() == "aes" and len(output) == 3 and isinstance(output, tuple):
            ciphertext, key, nonce = output
            print(f"Ciphertext : {ciphertext}")
            print(f"Key : {key}")
            print(f"Nonce : {nonce}")
        elif isinstance(output, list) and algchoice1.lower() == "cc":
            for item in output:
                print(item)
        elif algchoice1.lower() == "ft" and len(output) == 2 and isinstance(output, tuple):
            text, key = output
            print(f"Ciphertext : {text}")
            print(f"Key : {key}")
        else:
            print(f"Result : {output}")
        if datapreference:
            with open("Encryption tool.txt", "a") as f:
                f.write(f"Date and time of writing : {datetime.now()}\n")
                if algchoice1.lower() == "aes" and len(output) == 3 and isinstance(output, tuple):
                    ciphertext, key, nonce = output
                    f.write(f"Ciphertext : {ciphertext}\n")
                    f.write(f"Key : {key}\n")
                    f.write(f"Nonce : {nonce}\n")
                elif isinstance(output, list) and algchoice1.lower() == "cc":
                    for item in output:
                        f.write(item + "\n")
                elif algchoice1.lower() == "ft" and len(output) == 2 and isinstance(output, tuple):
                    text, key = output
                    f.write(f"Ciphertext : {text}\n")
                    f.write(f"Key : {key}\n")
                else:
                    f.write(str(output) + "\n")
                f.write("\n")
    else:
        print("No output!")
try:
    print("To exit, press CTRL + C")
    if input("Would you like a rundown of the types of encryption(Y/N) : ").lower() == "y":
        print("Caesar cipher - the Caesar cipher is a very simple encryption algorithm. It shifts the letters and numbers by a set amount, making the text easily decipherable. It is low-security, and shouldn't be used for actually important data.")
        print("Jakov's algorithm - Jakov's algorithm is a custom algorithm I made that takes a letter's number (1-26) and adds a certain amount to it, then multiplies and separates characters with forward slashes (/). It is low-security, and shouldn't be used for actually important data.")
        print("Base encodings - Base16/Base32/Base64/Base85 are data encodings. They convert binary or text into readable characters with no secret key, so anyone can decode them—useful for formatting, not secrecy.")
        print("SHA-256 hash - SHA256 is a one way hashing function that allows for the checking of data against other data for tampering.")
        print("AES encryption - AES (Advanced Encryption Standard) is a strong encryption algorithm used in real-world security. It keeps data secret and detects tampering because it uses multiple tampering checks.")
        print("Fernet encryption - Fernet is a very simple, but secure encryption algorithm. It uses one key to encrypt and decrypt data.")
    while True:
        loop()
except KeyboardInterrupt:
    print("\nGoodbye!")