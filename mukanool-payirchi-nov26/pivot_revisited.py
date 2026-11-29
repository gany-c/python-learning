def swap(in_list: [int], x: int, y: int):

    temp = in_list[x]
    in_list[x] = in_list[y]
    in_list[y] = temp


def place_pivot(in_list: [int], start: int, end: int) -> int:
    """
    Intuition:
    1. Tripartite partition is good, i.e. lower-zone, pivot, higher-zone
    2. you seem to understand it better than 2 zones, and pivot may be in either i.e. the push 0s problem
    3. Think of these testcases while designing:
    3.4. The pivot is the largest, so the counter goes beyond end
    3.5. The pivot is the smallest, so the counter stays at pivot + 1 = start
    3.6. Important - The 2 counters meet in the middle and the central element is still unprocessed
    3.7. Same as above , but the counters cross
    4. Using a While(true) and 2 different exit conditions seems to be the most intuitive
    :param in_list:
    :param start:
    :param end:
    :return:
    """

    pivot = in_list[start]
    i = start + 1
    j = end

    while True:

        while i <= j and in_list[i] <= pivot:
            i = i + 1

        while i < j and in_list[j] > pivot:
            j = j - 1

        if i < j:
            swap(in_list, i, j)
            i = i + 1
            j = j - 1
        elif i > j:
            swap(in_list, start, i - 1)
            return i - 1
        else:
            # i and j are equal, this value at i,j is still unprocessed
            if in_list[i] > pivot:
                swap(in_list, start, i - 1)
                return i - 1
            else:
                swap(in_list, start, i)
                return i


if __name__ == "__main__":
    samp_list = [5, 8, 9, 3]
    # swap(samp_list, 2, 3)

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    samp_list = [9, 3]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    # pivot is the largest
    samp_list = [9, 3, 4, 5, 6, 7]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    # reusing the update array, but with the same dimensions
    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    # pivot is the smallest
    samp_list = [9, 33, 44, 55, 66, 77]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    # pivot must be placed in the middle of remainder  of the array
    # remainder's length is an odd number
    samp_list = [9, 3, 4, 55, 66, 77]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    # pivot must be placed in the middle of remainder  of the array
    # remainder's length is an even number
    samp_list = [8, 3, 4, 55, 66]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

    samp_list = [8]

    pivot = place_pivot(samp_list, 0, len(samp_list) - 1)
    print(pivot)
    print(samp_list)

