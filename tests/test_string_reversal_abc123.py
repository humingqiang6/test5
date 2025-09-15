import pytest

def reverse_string(s):
    """Function to reverse a string"""
    return s[::-1]

def test_reverse_string():
    """Test case for reversing a string"""
    # Test with a regular string
    assert reverse_string("hello") == "olleh"
    
    # Test with an empty string
    assert reverse_string("") == ""
    
    # Test with a single character
    assert reverse_string("a") == "a"
    
    # Test with a palindrome
    assert reverse_string("racecar") == "racecar"
    
    # Test with special characters and spaces
    assert reverse_string("hello world!") == "!dlrow olleh"
    
    # Test with numbers as string
    assert reverse_string("12345") == "54321"

def test_reverse_string_with_unicode():
    """Test case for reversing strings with unicode characters"""
    # Test with unicode characters
    assert reverse_string("héllo") == "olléh"
    
    # Test with emojis
    assert reverse_string("👋world") == "dlrow👋"

if __name__ == "__main__":
    pytest.main([__file__])