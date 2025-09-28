# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!

#3. Remove Duplicates (Keep Order)
#Return the values in the order they first appeared, without duplicates.
#Input: ["apple", "banana", "apple", "kiwi", "banana"]
#Output: ["apple", "banana", "kiwi"]

def remove_duplicates_keep_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            result.append(item)
            seen.add(item)
    return result

# Test cases
print(remove_duplicates_keep_order(["apple", "banana", "apple", "kiwi", "banana"]))  # ["apple", "banana", "kiwi"]
print(remove_duplicates_keep_order([]))  # []
print(remove_duplicates_keep_order(["x", "x", "x"]))  # ["x"]