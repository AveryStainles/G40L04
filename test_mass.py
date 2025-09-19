from colorama import init, Fore
from mass import *

def print_pass(the_data, i):
    print(f'{Fore.GREEN}Test {i} with {the_data} passed')


def print_fail(the_data, i):
    print(f'''{Fore.RED}*** Test {i} with {the_data} failed.''')


def print_tests():
    # declare objects
    _test_default = Mass(10)
    _test_pounds = Mass(10, "lb")
    _test_grams = Mass(10000, "g")
    _test_mg = Mass(100000, "mg")
    _test_stone = Mass(10, "stone")
    _test_ounce = Mass(16, "oz")
    _test_kg = Mass(15, "kg")

    print('''
Test #1 - simple declarations
-----------------------------''')
    # declare a couple of objects
    test_objects = (
        _test_default,
        _test_pounds,
        _test_grams,
        _test_mg,
        _test_stone,
        _test_ounce,
        _test_kg
    )

    test_print_out = (
        "10.00 kg",
        "4.54 kg",
        "10.00 kg",
        "0.10 kg",
        "63.50 kg",
        "0.45 kg",
        "15.00 kg"
    )

    test_repr_out = (
        "Mass(10.00, kg)",
        "Mass(10.00, lb)",
        "Mass(10000.00, g)",
        "Mass(100000.00, mg)",
        "Mass(10.00, stone)",
        "Mass(16.00, oz)",
        "Mass(15.00, kg)"
    )

    for i, test_obj in enumerate(test_objects):
        try:
            assert str(test_obj) == test_print_out[i], f'Expected {test_print_out[i]} received {str(test_obj)}'
            print_pass(f'print of {test_obj}', i+1)
            assert repr(test_obj) == test_repr_out[i], f'Expected {test_repr_out[i]} received {repr(test_obj)}'
            print_pass(f'repr of {repr(test_obj)}', i+1)

        except AssertionError as test_data:
            print_fail(test_data, i+1)
            continue


def add_tests():
    print('''
    
    
Test #2 - Addition
------------------''')
    # declare objects
    _test_default = Mass(10)
    _test_pounds = Mass(10, "lb")
    _test_grams = Mass(10000, "g")
    _test_mg = Mass(100000, "mg")
    _test_stone = Mass(10, "stone")
    _test_list = [Mass(10), Mass(22, 'lb'), Mass(1000, 'g'), Mass(10, 'stone'), Mass(1000000, 'mg'), Mass(1, 'oz')]
    _test_list2 = [Mass(1, 'oz'), Mass(10), Mass(22, 'lb'), Mass(1000, 'g'), Mass(10, 'stone'), Mass(1000000, 'mg')]
    _test_inc = Mass(10)

    test_objects = (
        _test_default + _test_pounds,
        _test_default + 5,
        _test_mg + _test_default + _test_grams,
        sum(_test_list),
        sum(_test_list2),
        8 + _test_pounds
    )

    test_add_out = (
        "Mass(14.54, kg)",
        "Mass(15.00, kg)",
        "Mass(20100000.00, mg)",
        "Mass(85.51, kg)",
        "Mass(3016.24, oz)",
        "Mass(27.64, lb)"
    )

    for i, test_obj in enumerate(test_objects):
        try:
            assert repr(test_obj) == test_add_out[i], f'Expected {test_add_out[i]} received {repr(test_obj)}'
            print_pass(f'print of {repr(test_obj)}', i+1)

        except AssertionError as test_data:
            print_fail(test_data, i+1)
            continue

    _test_inc += 5
    try:
        assert repr(_test_inc) == "Mass(15.00, kg)", f'Expected Mass(15.00, kg) received {repr(_test_inc)}'
        print_pass(f'Incremental test of {repr(_test_inc)}', 1)
    except AssertionError as test_data:
        print_fail(test_data, 1)
    _test_inc += _test_stone
    try:
        assert repr(_test_inc) == "Mass(78.50, kg)", f'Expected Mass(78.50, kg) received {repr(_test_inc)}'
        print_pass(f'Incremental test of {repr(_test_inc)}', 2)
    except AssertionError as test_data:
        print_fail(test_data, 2)
    _test_stone += _test_grams
    try:
        assert repr(_test_stone) == "Mass(11.57, stone)", f'Expected Mass(11.57, stone) received {repr(_test_stone)}'
        print_pass(f'Incremental test of {repr(_test_stone)}', 3)
    except AssertionError as test_data:
        print_fail(test_data, 3)


def sub_tests():
    print('''


Test #3 - Test all subtraction cases
------------------------------------''')
    _test_default = Mass(10)
    _test_pounds = Mass(10, "lb")
    _test_grams = Mass(10000, "g")
    _test_mg = Mass(100000, "mg")
    _test_stone = Mass(10, "stone")
    _test_ounce = Mass(16, "oz")
    _test_kg = Mass(15, "kg")
    _test_dec = Mass(10)

    test_objects = (
        _test_default - _test_pounds,
        _test_default - 6,
        _test_default - _test_pounds - _test_mg - 1,
        _test_default - 200,
        _test_stone - _test_ounce
    )

    test_sub_out = (
        "Mass(5.46, kg)",
        "Mass(4.00, kg)",
        "Mass(4.36, kg)",
        "Mass(0.00, kg)",
        "Mass(9.93, stone)"
    )

    for i, test_obj in enumerate(test_objects):
        try:
            assert repr(test_obj) == test_sub_out[i], f'Expected {test_sub_out[i]} received {repr(test_obj)}'
            print_pass(f'print of {repr(test_obj)}', i+1)

        except AssertionError as test_data:
            print_fail(test_data, i+1)
            continue

    _test_dec -= 5
    try:
        assert repr(_test_dec) == "Mass(5.00, kg)", f'Expected Mass(5.00, kg) received {repr(_test_dec)}'
        print_pass(f'Decremental test of {repr(_test_dec)}', 1)
    except AssertionError as test_data:
        print_fail(test_data, 1)
    _test_dec -= _test_mg
    try:
        assert repr(_test_dec) == "Mass(4.90, kg)", f'Expected Mass(4.90, kg) received {repr(_test_dec)}'
        print_pass(f'Decremental test of {repr(_test_dec)}', 2)
    except AssertionError as test_data:
        print_fail(test_data, 2)
    _test_stone -= _test_grams
    try:
        assert repr(_test_stone) == "Mass(8.43, stone)", f'Expected Mass(9.43, stone) received {repr(_test_stone)}'
        print_pass(f'Decremental test of {repr(_test_stone)}', 3)
    except AssertionError as test_data:
        print_fail(test_data, 3)

def comp_tests():
    print('''


Test #4 - Test comparisons
--------------------------''')

    _test_comp1 = Mass(1)
    _test_comp2 = Mass(1000, "g")
    _test_comp3 = Mass(2.2, "lb")
    _test_comp4 = Mass(1, "stone")
    _test_comp5 = Mass(14, "lb")
    _test_comp6 = Mass(1010, "g")
    _test_comp7 = Mass(100)
    _test_comp8 = Mass(101)

    count = 1
    try:
        assert _test_comp1 == _test_comp2, f'Equality tested failed for {repr(_test_comp1)} and {repr(_test_comp2)}'
        print_pass(f'comparison: {repr(_test_comp1)} = {repr(_test_comp2)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)
    count += 1
    try:
        assert _test_comp1 == _test_comp3, f'Equality tested failed for {repr(_test_comp1)} and {repr(_test_comp3)}'
        print_pass(f'comparison: {repr(_test_comp1)} = {repr(_test_comp3)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)
    count += 1
    try:
        assert _test_comp4 == _test_comp5, f'Equality tested failed for {repr(_test_comp4)} and {repr(_test_comp5)}'
        print_pass(f'comparison: {repr(_test_comp4)} = {repr(_test_comp5)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)

    count += 1
    try:
        assert not (_test_comp1 == _test_comp6), f'Inequality tested failed for {repr(_test_comp1)} and {repr(_test_comp6)}'
        print_pass(f'comparison: {repr(_test_comp1)} != {repr(_test_comp6)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)

    count += 1
    try:
        assert not (_test_comp7 > _test_comp8), f'Greater than test failed for {repr(_test_comp7)} and {repr(_test_comp8)}'
        print_pass(f'comparison: {repr(_test_comp7)} not > {repr(_test_comp8)} ', count)
        assert _test_comp7 < _test_comp8, f'Less than test failed for {repr(_test_comp7)} and {repr(_test_comp8)}'
        print_pass(f'comparison: {repr(_test_comp7)} < {repr(_test_comp8)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)

    count += 1
    try:
        assert _test_comp8 > _test_comp7, f'Greater than test failed for {repr(_test_comp8)} and {repr(_test_comp7)}'
        print_pass(f'comparison: {repr(_test_comp8)} > {repr(_test_comp7)} ', count)
        assert not (_test_comp8 < _test_comp7), f'Less than test failed for {repr(_test_comp8)} and {repr(_test_comp7)}'
        print_pass(f'comparison: {repr(_test_comp8)} not < {repr(_test_comp7)} ', count)
    except AssertionError as test_data:
        print_fail(test_data, count)

def exception_tests():
    print('''


Test #5 - Test Exceptions
-------------------------''')
    count = 1
    try:
        error_one = Mass("abc")
        print_fail(f'Value error not thrown when value is string', count)
    except ValueError as msg:
        try:
            assert str(msg) == "Value must be a number", f'Value error does not have correct message. Received {msg}'
            print_pass(f'Value error thrown with message: {msg} as expected', count)
        except AssertionError as test_data:
            print_fail(test_data, count)
    count += 1

    try:
        error_one = Mass(-10)
        print_fail(f'Less than zero exception not thrown when value is negative', count)
    except MassLessThanZeroException as msg:
        try:
            assert str(msg) == "Value must be positive", f'Exception does not have correct message. Received {msg}'
            print_pass(f'Negative error thrown with message: {msg} as expected', count)
        except AssertionError as test_data:
            print_fail(test_data, count)

    count += 1
    try:
        error_one = Mass(10, "abc")
        print_fail(f'Incorrect unit exception not thrown', count)
    except UnitNotDefinedException as msg:
        try:
            assert str(msg) == "Unit cannot be used", f'Exception does not have correct message. Received {msg}'
            print_pass(f'Unit error thrown with message: {msg} as expected', count)
        except AssertionError as test_data:
            print_fail(test_data, count)


if __name__ == "__main__":
    init(autoreset=True)
    print_tests()
    add_tests()
    sub_tests()
    comp_tests()
    exception_tests()
