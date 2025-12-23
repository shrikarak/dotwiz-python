import json

class DotWiz:
    """
    A class that allows accessing dictionary keys using dot notation.
    """
    def __init__(self, data):
        if not isinstance(data, dict):
            raise TypeError("DotWiz only accepts dictionaries.")
        self._data = data

    def __getattr__(self, name):
        if name in self._data:
            value = self._data[name]
            if isinstance(value, dict):
                return DotWiz(value)
            return value
        raise AttributeError(f"'DotWiz' object has no attribute '{name}'")

    def __setattr__(self, name, value):
        if name == '_data':
            super().__setattr__(name, value)
        else:
            self._data[name] = value

    def __delattr__(self, name):
        if name in self._data:
            del self._data[name]
        else:
            raise AttributeError(f"'DotWiz' object has no attribute '{name}'")

    def to_dict(self):
        """
        Converts the DotWiz object back to a dictionary.
        """
        return self._data

    def to_json(self):
        """
        Converts the DotWiz object to a JSON string.
        """
        return json.dumps(self._data)
