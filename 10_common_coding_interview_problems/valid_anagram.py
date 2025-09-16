# Given 2 string s1 and s2, check if they are anagrams of each other.
# An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.
# For example, "listen" and "silent" are anagrams of each other.
# The function should return True if they are anagrams, and False otherwise.
# The function should be case insensitive, so "Listen" and "Silent" should also be considered anagrams.

def valid_anagram(s1: str, s2: str) -> bool:
    """
    Check if two strings are anagrams of each other.
    
    Args:
    s1 (str): First string.
    s2 (str): Second string.
    
    Returns:
    bool: True if s1 and s2 are anagrams, False otherwise.
    """
    # Remove spaces and convert to lowercase
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    # Sort the characters of both strings and compare
    return sorted(s1) == sorted(s2)

def are_anagrams(s1,s2):
    if len(s1) != len(s2):
        return False
    freq1 = {}
    freq2 = {}
    for ch in s1:
        if ch in freq1:
            freq1[ch] += 1
        else:
            freq1[ch] = 1
    for ch in s2:
        if ch in freq2:
            freq2[ch] += 1
        else:
            freq2[ch] = 1
    
    for key in freq1:
        if key not in freq2 or freq1[key] != freq2[key]:
            return False
    return True

# Test cases
if __name__ == "__main__":
    test_cases = [
        ("listen", "silent"),
        ("triangle", "integral"),
        ("apple", "pale"),
        ("rat", "car"),
        ("Astronomer", "Moon starer"),
        ("The Morse Code", "Here come dots"),
        ("Hello", "World")
    ]
    
    for s1, s2 in test_cases:
        result = valid_anagram(s1, s2)
        print(f"Are '{s1}' and '{s2}' anagrams? {result}")
# Output:
# Are 'listen' and 'silent' anagrams? True
# Are 'triangle' and 'integral' anagrams? True
# Are 'apple' and 'pale' anagrams? False
# Are 'rat' and 'car' anagrams? False
# Are 'Astronomer' and 'Moon starer' anagrams? True
# Are 'The Morse Code' and 'Here come dots' anagrams? True
# Are 'Hello' and 'World' anagrams? False

# The function checks if two strings are anagrams by sorting their characters and comparing the sorted results.
# The test cases include various examples to validate the function's correctness.
# The function is case insensitive and ignores spaces.
# The output shows whether each pair of strings are anagrams.
# The function is efficient and works well for small to medium-sized strings.
# The time complexity is O(n log n) due to sorting, where n is the length of the strings.
# The space complexity is O(n) for storing the sorted strings.
# The function can be further optimized for larger strings by using a frequency count approach.
# This would reduce the time complexity to O(n) and space complexity to O(1) if we use a fixed-size array for character counts.
# However, the current implementation is simple and easy to understand.
# The function can be used in various applications such as word games, cryptography, and text analysis.
# The function can be further extended to handle special characters and digits if needed.
# The function can also be modified to return the list of anagrams if needed.
# The function can be used as a utility function in larger applications.
# The function can be easily integrated into existing codebases.
# The function can be tested with various test cases to ensure its correctness.