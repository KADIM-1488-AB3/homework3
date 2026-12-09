def max_piece_length(lengths, k):
    low = 1
    high = max(lengths, default=0)

    while low <= high:
        middle = (low + high) // 2
        pieces = sum(length // middle for length in lengths)

        if pieces >= k:
            low = middle + 1
        else:
            high = middle - 1

    return high


if __name__ == "__main__":
    lengths = [10, 15, 20]
    k = 5
    print(max_piece_length(lengths, k))
