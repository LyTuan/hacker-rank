def find_palindromic_substring(string):
    n = len(string)
    palindromes = []

    def expand_from_center(left, right):
        while left >= 0 and right < n and string[left] == string[right]:
            if (right - left + 1) >= 3:
                palindromes.append(string[left: right + 1])
            left = left - 1
            right = right + 1
    for i in range(n):
        # Even
        expand_from_center(i, i)

        # Odd
        expand_from_center(i, i+1)

    return palindromes