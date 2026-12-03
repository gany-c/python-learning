def _process_num_part(code, code_index):

    # print("entry", code, code_index)
    ptr = code_index
    code_num_str = ''

    while ptr < len(code):
        if code[ptr].isdigit():
            code_num_str = code_num_str + code[ptr]
            ptr = ptr + 1
        else:
            # code index has encountered a char, so processing should resume
            # at the first char
            break

    # print("exit", code_num_str, ptr)
    return int(code_num_str), ptr


def _check_code_rec(code: str, code_index: int, target: str, target_index: int) -> bool:

    if code_index >= len(code) or target_index >= len(target):
        return False

    if not code[code_index].isdigit():
        if code[code_index] == target[target_index]:
            if code_index == len(code) - 1 and target_index == len(target) - 1:
                return True
            elif code_index < len(code) - 1 and target_index < len(target) - 1:
                return _check_code_rec(code, code_index + 1, target, target_index + 1)
            else:
                return False
        else:
            # code and target don't match in terms of length
            return False
    else:
        # All termination conditions have to be checked once we process digits as well
        code_num, new_code_index = _process_num_part(code, code_index)
        # g1d, god = pointers are at 1 and o; you get back 1; so you move from o to d
        # g3t, great = pointers are at 3 and r; you get back 3, so you move from 3 to t
        new_target_index = target_index + code_num

        if new_code_index == len(code) and new_target_index == len(target):
            return True
        elif new_code_index < len(code) and new_target_index < len(target):
            # print(" reinvoke:", new_code_index, new_target_index)
            return _check_code_rec(code, new_code_index, target, new_target_index)
        else:
            return False


def check_code(code: str, target: str) -> bool:
    if not code or not target:
        return False
    else:
        return _check_code_rec(code, 0, target, 0)


if __name__ == "__main__":

    print(check_code('f6k', 'facebook'))
    print(check_code('g3t', 'great'))
    print(check_code('g3t', 'greatness'))
    print(check_code('f6k', 'facebooko'))
    print(check_code('f6k1', 'facebooko'))
    print(check_code('f6k1', 'facebooto'))
    print(check_code('f6t1', 'facebooto'))
    print(check_code('f6t2', 'facebooto'))
    print(check_code('i18n', 'internationalization'))
