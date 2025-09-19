import os
current_directory = f"{os.getcwd()}\\Lab4_files"

def sum_column(filename):
    if (not os.path.isfile(filename)):
        return False
    
    value_sum = 0
    errors = 0

    with open(filename) as file:
        values = [x for x in (file.read().split('\n')) if x != '']
        [print(x) for x in values]            
        for value in values:
            try:
                value_sum += int(value)
            except:
                errors += 1   
    return (value_sum, errors)

def sum_all(filename):
    if (not os.path.isfile(filename)):
        return False
    
    value_sum = 0
    errors = 0

    with open(filename, 'r') as file:
        values = [value for line_values in file.readlines() for value in line_values.split(' ') if value != '']

        [print(x) for x in values if x != '' or x != '\n']            
        for value in values:
            try:
                value_sum += int(value)
            except:
                errors += 1   
    return (value_sum, errors)
        



if __name__ == "__main__":
    # Test valid sum_column
    result = sum_column(f"{current_directory}\\sumColumnExample.txt")
    print(f"Sum: {result[0]}\t| Errors: {result[1]}\n")

    # Test invalid sum_column
    result = sum_column(f"{current_directory}\\sumColumnBadExample.txt")
    print(f"Sum: {result[0]}\t| Errors: {result[1]}\n")

    # Test valid sum_all
    result = sum_all(f"{current_directory}\\sumAllExample.txt")
    print(f"Sum: {result[0]}\t| Errors: {result[1]}\n")

    # Test invalid sum_all
    result = sum_all(f"{current_directory}\\sumAllBadExample.txt")
    print(f"Sum: {result[0]}\t| Errors: {result[1]}\n")

