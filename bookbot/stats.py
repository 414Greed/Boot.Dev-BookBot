import os
import sys
from text_utils import get_book_text

def get_num_words():
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    words = book_text.split()
    num_words = len(words)
    return num_words

def get_num_characters():
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    lower_case_text = book_text.lower()
    
    num_characters = { "a" : lower_case_text.count("a") , "b" : lower_case_text.count("b") ,
                       "c" : lower_case_text.count("c") , "d" : lower_case_text.count("d") ,
                       "e" : lower_case_text.count("e") , "f" : lower_case_text.count("f") ,
                       "g" : lower_case_text.count("g") , "h" : lower_case_text.count("h") ,
                       "i" : lower_case_text.count("i") , "j" : lower_case_text.count("j") ,
                       "k" : lower_case_text.count("k") , "l" : lower_case_text.count("l") ,
                       "m" : lower_case_text.count("m") , "n" : lower_case_text.count("n") ,
                       "o" : lower_case_text.count("o") , "p" : lower_case_text.count("p") ,
                       "q" : lower_case_text.count("q") , "r" : lower_case_text.count("r") ,
                       "s" : lower_case_text.count("s") , "t" : lower_case_text.count("t") ,
                       "u" : lower_case_text.count("u") , "v" : lower_case_text.count("v") ,
                       "w" : lower_case_text.count("w") , "x" : lower_case_text.count("x") ,
                       "y" : lower_case_text.count("y") , "z" : lower_case_text.count("z") }
    
    num_special_characters = { "æ" : lower_case_text.count("æ") , "â" : lower_case_text.count("â") ,
                               "ê" : lower_case_text.count("ê") , "ë" : lower_case_text.count("ë") ,
                               "ô" : lower_case_text.count("ô")}   
   
    return num_characters, num_special_characters

def merge_character_counts(num_characters, num_special_characters):
    merged_chars = {}

    for char in num_characters:
        merged_chars[char] = num_characters[char]
    
    for special_char in num_special_characters:
        merged_chars[special_char] = num_special_characters[special_char]
    
    return merged_chars

def sorted_character_counts(merged_chars):
    sorted_chars = {}
    max_so_far = float('-inf')
    while len(sorted_chars) < len(merged_chars):
        current_max_char = None
        for char in merged_chars:
            if char not in sorted_chars:
                if merged_chars[char] > max_so_far:
                    max_so_far = merged_chars[char]
                    current_max_char = char
        if current_max_char is not None:
            sorted_chars[current_max_char] = merged_chars[current_max_char]
            max_so_far = float('-inf')
    return sorted_chars



        
        