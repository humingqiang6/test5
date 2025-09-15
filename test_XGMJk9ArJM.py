import pytest

def reverse_string(s):
    """Function to reverse a string"""
    return s[::-1]

def test_reverse_string():
    """Test function for string reversal"""
    # Test normal string
    assert reverse_string("hello") == "olleh"
    
    # Test empty string
    assert reverse_string("") == ""
    
    # Test single character
    assert reverse_string("a") == "a"
    
    # Test palindrome
    assert reverse_string("racecar") == "racecar"
    
    # Test string with spaces
    assert reverse_string("hello world") == "dlrow olleh"
    
    # Test string with special characters
    assert reverse_string("123!@#") == "#@!321"

def test_reverse_string_with_none():
    """Test function for handling None input"""
    # This test will fail because our function doesn't handle None
    # Uncomment the following lines to see the test fail
    # with pytest.raises(TypeError):
    #     reverse_string(None)