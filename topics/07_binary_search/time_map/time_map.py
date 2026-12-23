# Per key, set() timestamps are strictly increasing.
# get() returns the value with the largest timestamp <= the given one, or "" if none.
class TimeMap:
    def __init__(self) -> None:
        # TODO: set up your storage here
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        # TODO: implement
        pass

    def get(self, key: str, timestamp: int) -> str:
        # TODO: implement
        return ""
