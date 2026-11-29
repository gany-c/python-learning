def _get_permutations_rec(in_char_list, pos, prefix_list):
    # print("prefix_list", prefix_list)
    output_list = []

    if pos == len(in_char_list) - 1:
        for item in in_char_list:
            if item not in prefix_list:
                terminator = prefix_list[0:]
                terminator.append(item)
                output_list.append(terminator)
    else:
        for item in in_char_list:
            if item not in prefix_list:
                new_prefix = prefix_list[0:]
                new_prefix.append(item)
                interim_list = _get_permutations_rec(in_char_list, pos + 1, new_prefix)
                output_list.extend(interim_list)

    return output_list


def get_permutations(in_str: str) -> [str]:
    """
    Python concepts:
    1. array[0:] returns a duplicate of the array.
    2. But append() returns None and modifies in place.
    :param in_str:
    :return:
    """
    if not in_str or len(in_str) < 2:
        return [in_str]

    in_char_list = list(in_str)
    list_of_lists = _get_permutations_rec(in_char_list, 0, [])

    list_of_str = [''.join(perm) for perm in list_of_lists]
    return list_of_str


if __name__ == "__main__":
    print(get_permutations(''))
    print(get_permutations('a'))
    print(get_permutations('ab'))
    print(get_permutations('abc'))
    print(get_permutations('zyxwv'))
