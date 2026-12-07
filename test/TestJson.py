import json
from json import JSONEncoder
from datetime import datetime

class BIND_HISTORY_MODEL():
    def __init__(self, *args):
        self.ADDS = args[0]
        self.DELS = args[1]
        self.UPDATES = args[2]

        self.TIMESTAMP = datetime.now()


class MyEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S')
        return obj.__dict__


class Json():
    def deserialize(self, jsonStr:str) -> dict:
        return json.loads(data)
        
    def serialize(self, obj:object) -> str:
        return MyEncoder().encode(obj)

js = Json()
print(js.serialize(BIND_HISTORY_MODEL(['111','222'], ['111','222'], ['111','222'])))

v = json.loads('{"ADDS": ["111", "222"], "DELS": ["111", "222"], "UPDATES": ["111", "222"], "TIMESTAMP": "2024-03-21 15:11:48"}')

print(type(v))
print(v["ADDS"])