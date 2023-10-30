
def get_overhangs_list(length):
    total_possibilities: int = 4 ** length
    all_overhangs: list = []
    sub_array = ["a", "t", "g", "c"]
    start_array: list = create_start_array(length)
    # start_array: list = [
    #     ["a", "t", "g", "c"],
    #     ["a", "t", "g", "c"],
    #     ["a", "t", "g", "c"]
    # ]
    matrix_rotation_tracker: list = [0 for i in range(length)]
    working_array: list = create_start_array(length)

    while len(all_overhangs) != total_possibilities:
        if sum(matrix_rotation_tracker) != 0:
            if working_array == start_array:
                break                
        get_matrix_snapshot(working_array, all_overhangs)
        rotate_matrix(working_array, matrix_rotation_tracker)
        # print(working_array)
        # print(matrix_rotation_tracker)


    return all_overhangs

def get_matrix_snapshot(matrix: list, overhangs: list) -> None:

    temp_string = ""
    temp_index = 0
    while temp_index < 4: # length of array with DNA nucleotides ["a", "t", "g", "c"]
        for i, sub_list in enumerate(matrix):
            temp_string = temp_string + sub_list[temp_index]

        overhangs.append(temp_string)
        temp_string = ""
        temp_index += 1

    return overhangs

def rotate_matrix(matrix: list, tracker: list) -> None:
    for i, value in enumerate(tracker):
        if i == len(tracker) - 1:
            break

        temp = matrix[i].pop()
        matrix[i].insert(0, temp)

        tracker[i] += 1
        if tracker[i] % 4 != 0:
            break

    return

def create_start_array(length):
    array = []
    for i in range(length):
        array.append(["a", "t", "g", "c"])
    return array

def main() -> None:
    output = get_overhangs_list(5)
    test = [1,2,3,4]
    test[0] = 5
    print(output)
    print(len(output))
    return

if __name__ == '__main__':
    main()