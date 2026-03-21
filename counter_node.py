import os
import json


class CounterNode:
    _file = os.path.join(os.path.dirname(__file__), ".counter.json")

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "increment": ("FLOAT", {"default": 10.0}),
                "seed": (
                    "INT",
                    {
                        "default": 0,
                        "min": 0,
                        "max": 0xFFFFFFFFFFFFFFFF,
                        "control_after_generate": True,
                    },
                ),
            },
            "optional": {
                "reset": ("BOOLEAN", {"default": False}),
            },
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "count"
    CATEGORY = "ease"

    def count(self, increment, seed, reset):
        value = 0.0
        if os.path.exists(self._file):
            try:
                with open(self._file, "r") as f:
                    data = json.load(f)
                    value = float(data.get("value", 0))
            except:
                pass

        if reset:
            value = 0.0
        else:
            value += increment

        with open(self._file, "w") as f:
            json.dump({"value": value}, f)

        return (value,)


NODE_CLASS_MAPPINGS = {"Counter": CounterNode}
NODE_DISPLAY_NAME_MAPPINGS = {"Counter": "计数器"}
