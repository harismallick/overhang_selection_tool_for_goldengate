import json

def get_overhangs_list(length) -> list:
    total_possibilities: int = 4 ** length
    all_overhangs: list = []
    sub_array = ["a", "t", "g", "c"]
    start_array: list = create_start_array(length)
    matrix_rotation_tracker: list = [0 for i in range(length)]
    working_array: list = create_start_array(length)

    while len(all_overhangs) != total_possibilities:
        if sum(matrix_rotation_tracker) != 0: # Second termination clause once all matrix combinations have been explored
            if working_array == start_array:
                break                
        get_matrix_snapshot(working_array, all_overhangs)
        rotate_matrix(working_array, matrix_rotation_tracker)
        # print(working_array)
        # print(matrix_rotation_tracker)

    if unique_elements_check(all_overhangs):
        return (str(length), all_overhangs)
    
    return []

def get_matrix_snapshot(matrix: list, overhangs: list) -> None:

    temp_string = ""
    temp_index = 0
    while temp_index < 4: # length of array with DNA nucleotides ["a", "t", "g", "c"]
        for i, sub_list in enumerate(matrix):
            temp_string = temp_string + sub_list[temp_index]

        overhangs.append(temp_string)
        temp_string = ""
        temp_index += 1

    return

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

def create_start_array(length) -> list:
    array = []
    for i in range(length):
        array.append(["a", "t", "g", "c"])
    return array

def unique_elements_check(array: list) -> bool:

    arr_set = set(array)
    if len(arr_set) == len(array):
        return True
    
    return False

def write_to_json(key, value, type="unfiltered") -> None:
    path = "./metadata/igap_meta.json"
    with open(path, 'r') as file:
        json_object = json.load(file)

    with open(path, 'w') as file:
        if str(key) not in json_object["overhangs"].keys():
            json_object["overhangs"][str(key)] = dict()

        json_object["overhangs"][str(key)][type] = value

        json.dump(json_object, file, indent=4)
    return

def main() -> None:
    length, output = get_overhangs_list(4)
    write_to_json(length, output)

    print(output)
    print(len(output))
    return

if __name__ == '__main__':
    main()