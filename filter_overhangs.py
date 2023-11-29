import json
from generate_gg_overhangs import write_to_json
from overhang_class import Overhang

def filter_conditions_to_json(path: str, conditions: dict) -> None:
    with open(path, 'r') as file:
        json_object = json.load(file)

    with open(path, 'w') as file:
        if "filterConditions" not in json_object.keys():
            json_object["filterConditions"] = dict()

        for k, v in conditions.items():
            json_object["filterConditions"][k] = v

        json.dump(json_object, file, indent=4)
    return

def create_filtered_overhangs(oh_length: int, oh_json_path, **kwargs)-> list:
    """
    Pass in a json file containing all permutations of n-length overhangs in the format:\n
    "overhangs"["n-length"]["unfiltered"]: [array of permutations]\n

    This array of permutations will be filtered using the conditions specified in the json file in the format:\n

     "filterConditions": {
        "gcPercentLow": int,
        "gcPercentHigh": int,
        "isPalindrome": bool,
        "homopolymerMax": int
    }\n

    If the filter conditions are not present in the json object, they can be input as kwargs in the same format described above.

    """
    with open(oh_json_path, 'r') as file:
        json_object = json.load(file)

    if "filterConditions" not in kwargs.keys():
        if "filterConditions" not in json_object.keys():
            raise KeyError("Filter conditions not found. Check key:value pair or json file for 'filterConditions'.")
        
        filter_conditions = json_object["filterConditions"]

    else:
        filter_conditions = kwargs["filterConditions"]

    unfiltered_array: list = json_object["overhangs"][str(oh_length)]["unfiltered"]
    filtered_array: list = []

    for overhang in unfiltered_array:
        oh_object = Overhang(overhang)

        if oh_object.is_dna_palindrome:
            continue
        if oh_object.homopolymer_percent > int(filter_conditions["homopolymerMax"]):
            continue
        if int(oh_object.gc_percentage) not in range(int(filter_conditions["gcPercentLow"]), int(filter_conditions["gcPercentHigh"])):
            continue

        filtered_array.append(oh_object.sequence)

    print(f"Size of filtered array: {len(filtered_array)}")
    print(f"Size of unfiltered array: {len(unfiltered_array)}")

    return filtered_array

def main():
    path = "./metadata/igap_meta.json"
    # filter_conditions = {
    #     "gcPercentLow": 40,
    #     "gcPercentHigh": 80,
    #     "isPalindrome": False,
    #     "homopolymerMax": 75
    # }
    # filter_conditions_to_json(path, filter_conditions)
    # print("Filter conditions added to json file.")
    filtered_data = create_filtered_overhangs(4, path)
    write_to_json(4, filtered_data, type="filtered")

    return

if __name__ == '__main__':
    main()