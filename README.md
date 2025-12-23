# DotWiz

A simple Python library for accessing dictionary keys using dot notation.

## Installation

```bash
pip install dotwiz
```

## Usage

```python
from dotwiz import DotWiz

# Create a DotWiz object from a dictionary
data = {
    "name": "John Doe",
    "age": 30,
    "address": {
        "street": "123 Main St",
        "city": "Anytown"
    }
}

dw = DotWiz(data)

# Access dictionary keys using dot notation
print(dw.name)  # Output: John Doe
print(dw.age)  # Output: 30
print(dw.address.street)  # Output: 123 Main St

# You can also modify the dictionary
dw.age = 31
print(dw.age)  # Output: 31

# And add new keys
dw.email = "john.doe@example.com"
print(dw.email) # Output: john.doe@example.com

# Convert back to a dictionary
d = dw.to_dict()
print(d)
# Output:
# {
#     'name': 'John Doe',
#     'age': 31,
#     'address': {
#         'street': '123 Main St',
#         'city': 'Anytown'
#     },
#     'email': 'john.doe@example.com'
# }
```
