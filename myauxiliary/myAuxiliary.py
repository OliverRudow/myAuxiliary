"""myAuxiliary.py."""

__title__: str = "myAuxiliary"
__version__: str = "0.4.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

from datetime import datetime
from os import path
import time
from typing import Pattern
from re import search, VERBOSE, compile, sub
from pathlib import Path
import xml.etree.ElementTree as ElementTree

# HTML Umlauts
SET_GERMAN_UMLAUTS = {'&auml;', '&ouml;', '&uuml;', '&Auml;', '&Ouml;', '&Uuml;', '&szlig;'}

RE_COMBINE_WHITESPACE: Pattern[str] = compile(r"\s+")


def check_date_in_object_name(str_object_name: str) -> bool:
    """
        check however the table or a file offers a leading or tailing date of the format _YYYYMMDD or YYYYMMDD_
    """
    return bool(search(r"""
        (_?\d{8}_?)
        """, str_object_name, VERBOSE))


def check_file_exists(str_file_name_in: str) -> bool:
    """
        Function checks whatever a file exists and is not empty
    """
    my_file = Path(str_file_name_in)
    return my_file.is_file() and my_file.stat().st_size > 0


def check_nested_list(lst: list) -> bool:
    """
        check whatever a list contains a list
    """
    return isinstance(lst, list) and any(isinstance(element, list) for element in lst)


def add_date_to_object_name(str_object_name: str, str_position: str) -> str:
    """
        Function to add current date to a file- or table name.
        Example: test.html --> 20231227_test.html

        strPosition is either leading or tailing

    """
    current_date = datetime.now().strftime('%Y%m%d')

    if str_position == 'leading':
        file_dir = path.dirname(str_object_name)
        file_name = Path(str_object_name).name
        new_file_name = current_date + '_' + file_name
        return str(path.join(file_dir, new_file_name))
    else:
        # If it's an existing file, add date as leading instead of tailing
        if Path(str_object_name).is_file():
            print(f'---- ValueError in {__title__}, {add_date_to_object_name.__name__}: '
                  f'the Object {str_object_name} is identified to be a File, Date added as leading String -----')
            file_dir = path.dirname(str_object_name)
            file_name = Path(str_object_name).name
            new_file_name = current_date + '_' + file_name
            return str(path.join(file_dir, new_file_name))
        return str_object_name + '_' + current_date


def count_set_intersection(set_a: set, set_b: set) -> int:
    """
        Function returns the number of matches of two sets
    """
    return len(set_a & set_b)


def get_index_of_character_in_string(string: str, character: str) -> int:
    return string.find(character)


def create_pattern(set_characters: set) -> Pattern[str]:
    """
        Return a regex pattern which matches at least one of Characters as given within the set
    """
    str_pattern = '|'.join(sorted(set_characters))
    return compile(str_pattern)


def remove_extra_spaces(str_text: str) -> str:
    """
        clean initial text from non-breaking and extra spaces
    """
    return RE_COMBINE_WHITESPACE.sub(' ', str_text)


def remove_quotation_marks(str_text: str) -> str:
    """
        remove single and double quotation marks from a string
        to prevent any trouble with sqlite
    """
    for mark in ('"', "'", "„"):
        str_text = str_text.replace(mark, '')
    return str_text


def remove_cdata_from_xml(xml_string: str) -> str:
    # Parse the XML string
    root = ElementTree.fromstring(xml_string)

    # Function to recursively remove CDATA sections
    def strip_cdata(element):

        if element.text and element.text.startswith('<![CDATA[') and element.text.endswith(']]>'):

            element.text = element.text[9:-3]  # Remove CDATA tags

        for child in element:

            strip_cdata(child)

    strip_cdata(root)

    # Convert the XML tree back to a string
    return ElementTree.tostring(root, encoding='unicode')


def get_last_modification_from_file(str_file_name_in: str) -> str:

    struct_time = time.localtime(path.getmtime(str_file_name_in))

    # ISO-Format with zero-padded month and day
    return time.strftime('%Y-%m-%d', struct_time)

def calc_business_days(str_start_date: str | datetime.date, str_end_date: str | datetime.date) -> int:
    """
    Calculate business days between two dates (end-date is exclusive).
    """
    from datetime import date, timedelta

    # Parse string dates if needed
    if isinstance(str_start_date, str):
        start = datetime.strptime(str_start_date, '%Y-%m-%d').date()
    else:
        start = str_start_date

    if isinstance(str_end_date, str):
        end = datetime.strptime(str_end_date, '%Y-%m-%d').date()
    else:
        end = str_end_date

    # Count weekdays (Monday=0 to Friday=4)
    count = 0
    current = start
    while current < end:
        if current.weekday() < 5:
            count += 1
        current += timedelta(days=1)
    return count


if __name__ == "__main__":
    str_file_name = 'Oliver_' + datetime.now().strftime('%Y%m%d') + '.txt'
    print(str_file_name)
    print(check_date_in_object_name(str_file_name))

    print(calc_business_days('2026-10-17', '2026-10-21'))  # 2 (Fri 17 + Mon 20; Sat-Sun skipped)


