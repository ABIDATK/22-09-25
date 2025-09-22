dict1 ={'a': 1, 'b': 2, 'c': 3}
print("Dictionary 1:", dict1)
dict2={'d': 1, 'e': 2, 'f': 3}
print("Dictionary 2:", dict2)
merge=dict1.copy()
merge.update(dict2)
print("Merged Dictionary:", merge)
