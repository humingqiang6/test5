import pytest

def reverse_string(s):
    """Function to reverse a string"""
    return s[::-1]

def test_reverse_string():
    """Test case for string reversal function"""
    # Test with a regular string
    assert reverse_string("hello") == "olleh"
    
    # Test with an empty string
    assert reverse_string("") == ""
    
    # Test with a single character
    assert reverse_string("a") == "a"
    
    # Test with a palindrome
    assert reverse_string("racecar") == "racecar"
    
    # Test with numbers and special characters
    assert reverse_string("12345!@#") == "#@!54321"

def test_reverse_string_with_spaces():
    """Test case for string reversal with spaces"""
    assert reverse_string("hello world") == "dlrow olleh"

def test_reverse_string_case_sensitivity():
    """Test case for string reversal with different cases"""
    assert reverse_string("PyThOn") == "nOhTyP"