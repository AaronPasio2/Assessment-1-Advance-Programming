locations = ['dubai', 'paris', 'switzerland', 'London', 'amsterdam', 'New York']

print("Original list:", locations)
print("List length:", len(locations))
print()

print("Sorted alphabetically:", sorted(locations))
print()

print("Original list still:", locations)
print()

print("Reverse alphabetical:", sorted(locations, reverse=True))
print()

print("Original list again:", locations)
print()

locations.reverse()
print("After reverse():", locations)
print()

locations.sort()
print("After sort():", locations)
print()

locations.sort(reverse=True)
print("After sort(reverse=True):", locations)