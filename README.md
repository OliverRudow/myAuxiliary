# myAuxiliary

A lightweight Python utility module providing helper functions for string manipulation, file handling, date operations, and XML processing.

[![Python Version](https://shields.io)](https://python.org)
[![License: MIT](https://shields.io)](https://opensource.org)

## Overview

`myAuxiliary` is designed to simplify recurring tasks in Python projects, specifically tailored for data cleaning, timestamping files, and working with XML data structures without adding heavy external dependencies.

## Key Features

*   **File & Date Utilities:** Check file existence, safely append leading/trailing timestamps to filenames, and read file modification dates.
*   **Text Cleaning:** Remove redundant whitespaces, strip SQL-breaking quotation marks, and identify date patterns in strings.
*   **Data Structure Helpers:** Detect nested lists and compute intersections (matches) between sets.
*   **XML Processing:** Strip unwanted `<![CDATA[ ... ]]>` tags from XML strings automatically.

## Installation

Simply copy the `myAuxiliary.py` file into your project directory. 

### Prerequisites
The script uses Python standard libraries only. No external installations via `pip` are required.
*   Python 3.8 or higher

## Usage Examples

Import the module into your main script to use the helper functions:

```python
import myAuxiliary as aux

# 1. Add a leading date timestamp to a file path
file_path = "data/report.txt"
timestamped_path = aux.add_date_2_object_name(file_path, position="leading")
print(timestamped_path)  # Output: data/20260621_report.txt

# 2. Clean text for SQLite insertion
dirty_text = 'This is a „quoted“ text with "double" quotes.'
clean_text = aux.remove_quotation_marks(dirty_text)
print(clean_text)  # Output: This is a quoted text with double quotes.

# 3. Check if a file exists and contains data
is_valid = aux.check_file_exists("data/report.txt")
```

## API Reference Brief

| Function | Description |
| :--- | :--- |
| `check_date_in_object_name(name)` | Checks if a string contains a `YYYYMMDD` format. |
| `check_file_exists(path)` | Returns `True` if file exists and size > 0. |
| `check_nested_list(lst)` | Checks if a list contains another list. |
| `add_date_2_object_name(name, pos)` | Prepends or appends current date to a file/object name. |
| `get_number_of_matches_of_2_sets(a, b)` | Returns the total count of matching elements. |
| `remove_extra_spaces(text)` | Reduces multiple spaces/whitespaces to a single space. |
| `remove_quotation_marks(text)` | Strips single, double, and German quotation marks. |
| `remove_cdata_from_xml(xml_str)` | Cleans recursive CDATA tags from an XML string. |
| `get_last_modification_from_file(path)` | Returns the ISO modification date (`YYYY-M-D`). |

## Project Details

*   **Author:** Oliver Rudow
*   **Email:** oliver.rudow@googlemail.com
*   **Version:** 0.2.0
*   **Copyright:** Copyright 2026, Brain Center Höfen

## License

This project is licensed under the MIT License - see the LICENSE file for details.


# An example tuple from a definition file
config_entry = ("Database", "port", 5432, int)

# Safe access using Enum indices
section = config_entry[MyTuple.SECTION_NAME]
option = config_entry[MyTuple.OPTION_NAME]
value = config_entry[MyTuple.DATA_CONTENT]
data_type = config_entry[MyTuple.TYPE_OF_DATA]

print(f"Section: {section}, Option: {option}, Value: {value} (Type: {data_type})")
# Output: Section: Database, Option: port, Value: 5432 (Type: <class 'int'>)
```

### Type Validation Example
You can easily validate that the data content matches your declared type rule:

```python
if len(config_entry) == TUPLE_LEN:
    expected_type = config_entry[MyTuple.TYPE_OF_DATA]
    actual_value = config_entry[MyTuple.DATA_CONTENT]
    
    # Check if the value matches the expected type metadata
    if isinstance(actual_value, expected_type):
        print("Configuration entry is valid!")
    else:
        print("Type mismatch detected!")
```

## License
This project is licensed under the [MIT License](LICENSE).
