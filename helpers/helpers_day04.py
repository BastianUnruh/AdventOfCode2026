#----------------------------------
# PART 1
#----------------------------------


# makes list of barcodes from input dataset (string with \n linebreaks)
# returns list of string
def get_barcodes(data: str):
    barcodes = data.splitlines()
    return barcodes


# checks if a barcode is conflict-free at a specific pattern length.
# i.e. if for all positions at the same i % pattern length, the (non-?)
# characters are the same.
# Returns True if conflict-free, False if not, and None if empty barcode
# was provided
def conflict_free_at_pattern_length(barcode: str, pattern_length: int):
    if (barcode == "") or (pattern_length == 0):
        return None

    modulos = [i for i in range(pattern_length)] #possible results of barcode position % pattern length
    modulo_dict = {key: set() for key in modulos}

    for i in range(len(barcode)):
        modulo = i % pattern_length
        value_set = modulo_dict.get(modulo)
        value_set.add(barcode[i])

    valid_vals = 0
    for value in modulo_dict.values():

        color_list = list(value)

        if len(color_list) == 1:
            valid_vals +=1
        elif (len(color_list) == 2) and ("?" in color_list):
            valid_vals +=1
        else:
            continue

    if valid_vals == len(modulos):
        return True
    else:
        return False


# counts the minimum number of instructions necessary
# for the color pattern in a barcode.
# Takes barcode str, returns integer in range of 1 - len(barcode)
def count_instructions(barcode: str):
    if barcode == "":
        return 0

    count = -1
    for i in range(1, len(barcode)+1):
        if not conflict_free_at_pattern_length(barcode, i):
            continue
        else:
            count = i
            break

    if count >=1:
        return count
    else: # should not happen: maximum nr of instructions is barcode length
        print("Error: count instructions: Invalid at all pattern lengths")
        print(f"Faulty barcode: {barcode}")
        return None

# returns the sum of instructions in the input dataset, if treated as separate
# barcodes (encapsulates part 1 of the puzzle)
# Takes input dataset (str) and returns int
def sum_instructions(data: str):
    barcodes = get_barcodes(data)
    sum_ins = 0
    for barcode in barcodes:
        count_ins = count_instructions(barcode)
        sum_ins = sum_ins + count_ins
    return sum_ins

#----------------------------------
# PART 2
#----------------------------------

# turns input data into 1 long string by removing "\n" (this is what get_barcodes
# does internally) and fusing the strings in the list back together
def remove_newlines(data: str):
    barcodes = get_barcodes(data)
    long_barcode = "".join([x for x in barcodes])
    return long_barcode

# sums up the instructions in the data if they are treated as one long barcode
# takes input data, returns int
# encapsulates part 2 of the puzzle
def instructions_in_long_barcode(data):
    long_barcode = remove_newlines(data)
    instruction_count = count_instructions(long_barcode)
    return instruction_count

# checks whether the input data file is appropriate for the puzzle:
# File with multiple lines, containing only the characters roygbv?
def day4_correct_file(data: str):
    data_list = data.splitlines()
    if (not data_list) or (len(data_list) == 1):
        return False

    count_correct = 0
    for i in range(len(data_list)):
        if all(c in "roygbv?" for c in data_list[i]):
            count_correct += 1
        else:
            continue

    return count_correct == len(data_list)