def reverse_string(s):
    return s[::-1]
print(reverse_string("hello"))
print(reverse_string("Python"))

def is_palindrome(word):
    word = word.lower().replace(" ","")
    if word == word[::-1]:
        return True
    else:
        return False
print (is_palindrome("racecar")) # Output: True
print (is_palindrome("hello")) # Output: False
print (is_palindrome("A man a plan a canal Panama")) # Output: True
print(is_palindrome("madam"))

def find_max(numbers):
    current_max = numbers[0]

    for num in numbers:
        if num > current_max:
            current_max = num 
    return current_max 

print(find_max([4, 9, 1, 17, 2]))
print(find_max([-5, -9, -2, -12]))
print(find_max([42]))


def is_prime(number):
    if number <=1:
        return False
    for num in range(2,number):
        if number % num  == 0:
           return False
    return True
        
print(is_prime(2))
print(is_prime(11))  #Output: True  
print(is_prime(15))  #Output: False  
print(is_prime(1)) #Output:  False  
print(is_prime(0)) #Output:  False 



"""
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))
"""

def caesar_cipher(text, shift):
   
    result =''
    for char in text: 
        char_as_unicode = ord(char)
        if char.isalpha():
           if char_as_unicode>= ord('a') and char_as_unicode<= ord('z'):
            offset = ord('a')
           
           elif char_as_unicode >= ord('A') and char_as_unicode<= ord('Z'):
             offset = ord('A')
        
           char_as_unicode -= offset
           char_as_unicode += shift
           char_as_unicode = char_as_unicode % 26
           char_as_unicode += offset
           char = chr(char_as_unicode)


        result += char
    return result 

print(caesar_cipher("abc",3))
print(caesar_cipher("xyz", 2))  
print(caesar_cipher("Hello, World!", 5)) 
#print (ord('z'))
    