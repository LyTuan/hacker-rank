def reverse_string(string):
    return string[::-1]

def reverse_string_1(string):
    result = ''
    for i  in range(len(string)):
        result += string[len(string) - i - 1]
    return result