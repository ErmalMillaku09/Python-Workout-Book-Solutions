# retrieve value whether its int or str

class FlexibleDict(dict):
    def __getitem__(self, key):
        try:
            if key in self:
                pass
            elif str(key) in self:
                key = str(key)
            elif int(key) in self:
                key = int(key)
        except ValueError:
            pass
        return dict.__getitem__(self, key)



class StringKeyDict(dict):
    def __setitem__(self, key, value):

        return dict.__setitem__(self, str(key), value)


class RecentDict(dict):
    def __init__(self, max_members):
        super().__init__()
        self.max_members = max_members

    def __setitem__(self, key, value):
        if key in self:
            del self[key]
        elif len(self) >= self.max_members:
            oldest_key = next(iter(self))
            del self[oldest_key]
        return dict.__setitem__(self, key, value)


class FlatList(list):
    def append(self, obj) -> None:
        try:
            if iter(obj):
                self.extend(obj)
        except TypeError:
                self.append(obj)





ll = FlatList([1,2,3,4])
ll.append([1,2,3,4,5])
print(ll)


