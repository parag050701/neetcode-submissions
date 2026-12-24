class TimeMap:

    def __init__(self):
        self.state = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.state:
            self.state[key] = []
        self.state[key].append([value, timestamp])


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.state:
            return ""
        value = self.state[key]
        l = 0
        r = len(value) - 1
        result = ""
        while l <= r:
            mid = (l+r)//2
            if value[mid][1] > timestamp:
                r = mid - 1
            else:
                result = value[mid][0] if len(value)>0 else "" 
                l = mid + 1
        return result
