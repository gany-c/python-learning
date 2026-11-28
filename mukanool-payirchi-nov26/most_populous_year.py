#def _get_year_count_dict(ranges: [[int]]) -> {int, int}: - wrong format of type hints
def _get_year_count_dict(ranges: [[int]]) -> dict[int, int]:
    out_dict = {}

    for y_range in ranges:
        start = y_range[0]
        end = y_range[1]

        for year in range(start, end):
            if year not in out_dict:
                out_dict[year] = 1
            else:
                out_dict[year] = out_dict[year] + 1

    return out_dict


def most_populous_year(ranges: [[int]]) -> [int]:

    year_count_dict = _get_year_count_dict(ranges)
    # print(year_count_dict)

    max_count = 0
    max_count_years = []

    # mistake made - use enumerate for arrays, items for dict keys and values
    for year, year_count in year_count_dict.items():
        # print(year, year_count)
        if year_count < max_count:
            continue
        elif year_count == max_count:
            max_count_years.append(year)
        else:
            max_count = year_count
            max_count_years = [year]

    return max_count_years


if __name__ == "__main__":
    print(most_populous_year([[1950, 1980], [1978, 2008]]))
    print(most_populous_year([[1950, 1980], [1980, 2008]]))

