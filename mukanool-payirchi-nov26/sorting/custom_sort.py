def custom_sort(in_string: str, order_string: str) -> str:
    """
    if an alphabet appears earlier in order, it should appear
    earlier in the output

    :param in_string:
    :param order_string:
    :return:
    """

    if not in_string or not order_string:
        return None

    order_dict = {}

    i = 0
    for c in order_string:
        if c not in order_dict:
            order_dict[c] = i
        i = i + 1

    out_list = []
    for in_c in in_string:
        if in_c not in order_dict:
            continue

        inserted: bool = False
        for index, out_c in enumerate(out_list):
            if order_dict[in_c] <= order_dict[out_c]:
                out_list.insert(index, in_c)
                inserted = True
                break

        if not inserted:
            out_list.append(in_c)

    # return str(out_list) - doesn't convert to string
    return ''.join(out_list)


if __name__ == "__main__":

    print(custom_sort("trapezium", "zyxwvuts"))
    print(custom_sort("trapezium zygote", "zyxwvuts"))





