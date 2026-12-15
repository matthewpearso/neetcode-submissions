'''
Constraints/Scale:
How many requests of each type could there be?
How many unique keys can be expected? At most 10k

Edge cases/error handling:
Will there be invalid inputs?

Approach:

Use an array of size 1M to handle possible 1M unique keys

When putting

'''



class MyHashMap:

    def __init__(self):
        self.hashmap = [-1] * 1000001

    def put(self, key: int, value: int) -> None:
        self.hashmap[key] = value
        return
        

    def get(self, key: int) -> int:
        return self.hashmap[key]

    def remove(self, key: int) -> None:
        self.hashmap[key] = -1
        return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)