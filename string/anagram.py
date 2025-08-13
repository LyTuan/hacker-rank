from collections import Counter
def is_anagram(string1, string2):
    if len(string1) != len(string2):
        return False
    return sorted(string1) == sorted(string2)


def is_anagram_1(string1, string2):
    return Counter(string1.lower()) == Counter(string2.lower())
