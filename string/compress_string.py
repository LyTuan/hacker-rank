def compress_string(string):
    if not string:
        return ''
    compressed = []
    count = 0
    for i in range(1, len(string)):
        if string[i] == string[i - 1]:
            count += 1
        else:
            compressed.append(string[i] + str(count))
            count = 1
    compressed.append(string[-1] + str(count))
    return ''.join(compressed)
