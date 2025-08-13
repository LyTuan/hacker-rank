from string.reverse_string import reverse_string, reverse_string_1
from string.anagram import is_anagram, is_anagram_1
from string.palindromes import find_palindromic_substring
from string.vowels import count_vowels
from string.compress_string import compress_string
from array.two_sum import two_sum_o_n, two_sum_o_n_2
from array.rotate_array import rotate_array
from array.remove_duplicate import remove_duplicates
from array.find_miss_number import find_miss_number, find_miss_number_use_xor
from array.max_subarray_sum import max_subarray_sum
from math_challenge.prime import is_prime
if __name__ == "__main__":
    print('REVERSE STRING'.center(20, '-'))
    print(reverse_string('hello'))
    print(reverse_string_1('hello'))
    print()
    print('ANAGRAM'.center(20, '-'))
    print(is_anagram('hello', 'ollhe'))
    print(is_anagram_1('hello', 'ollhe'))
    print(is_anagram('hello', 'abc'))
    print(is_anagram_1('hello', 'abc'))
    print()
    print('PALINDROME'.center(20, '-'))
    print(find_palindromic_substring('abcdcba'))
    print(find_palindromic_substring('abcdcbaefebcdcba'))
    print()
    print('VOWELS'.center(20, '-'))
    print(count_vowels('abcdefghiklmnopqrstuv'))
    print(count_vowels('aebcaeoiu'))
    print()
    print('COMPRESS'.center(20, '-'))
    print(compress_string('aaaabbbbccccddd'))
    print()
    print('TWO SUM'.center(20, '-'))
    print(two_sum_o_n([2, 3, 4, 5, 6, 7, 8, 9], 17))
    print(two_sum_o_n_2([2, 3, 4, 5, 6, 7, 8, 9], 17))
    print()
    print('ROTATE'.center(20, '-'))
    print(rotate_array([1, 2, 3, 4, 5, 6, 7, 8, 9], 'L', 5))
    print(rotate_array([1, 2, 3, 4, 5, 6, 7, 8, 9], 'R', 5))
    print()
    print('DUPLICATE'.center(20, '-'))
    print(remove_duplicates([1, 2, 3, 4, 5, 6, 7, 8, 9, 2, 3, 4, 5, 6, 7]))
    print()
    print('MISS NUMBER'.center(20, '-'))
    print(find_miss_number([1, 2, 3, 4, 6, 7, 8, 9]))
    print(find_miss_number_use_xor([1, 2, 3, 4, 6, 7, 8, 9]))
    print()
    print('MAX SUBARRAY'.center(20, '-'))
    print(max_subarray_sum([1, 2, -3, 4, 5, -6, 7, -8, 9]))
    print()
    print('IS PRIME'.center(20, '-'))
    print('3 is prime: ', is_prime(3))
    print('4 is prime: ', is_prime(4))
    print('9 is prime: ', is_prime(9))
    print('11 is prime: ', is_prime(11))
