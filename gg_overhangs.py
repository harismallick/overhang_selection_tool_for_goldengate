
def get_overhangs_list(length):
    total_possibilities: int = 4 ** length
    all_overhangs: list = []
    start_array: list = [
        ["a" for i in range(length)],
        ["t" for i in range(length)],
        ["g" for i in range(length)],
        ["c" for i in range(length)]
    ]
    # while len(all_overhangs) != total_possibilities:
    for subarray in start_array:
        temp_overhang = "".join(subarray)
        if temp_overhang not in all_overhangs:
            all_overhangs.append(temp_overhang)


    return all_overhangs

def main() -> None:
    output = get_overhangs_list(3)
    test = [1,2,3,4]
    test[0] = 5
    print(output)
    return

if __name__ == '__main__':
    main()