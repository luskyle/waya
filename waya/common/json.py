import json
from json import JSONEncoder
from datetime import datetime


class MyEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S')
        return obj.__dict__


class Json():
    def deserialize(self, jsonStr:str) -> dict:
        return json.loads(data)
        
    def serialize(self, obj:object) -> str:
        return MyEncoder().encode(obj)


class BIND_HISTORY_MODEL():
    def __init__(self, adds:list, dels:list, updates:list):
        self.ADDS = adds
        self.DELS = dels
        self.UPDATES = updates
        self.TIMESTAMP = datetime.now()