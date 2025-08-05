"""
Custom exceptions for String Calculator.

Author: Rakshith Vikramraj
"""


class NegativeNumberException(Exception):
    """Exception raised when negative numbers are found in the input."""
    
    def __init__(self, negative_numbers: list):
        """
        Initialize the exception with a list of negative numbers.
        
        Args:
            negative_numbers: List of negative numbers found
        """
        self.negative_numbers = negative_numbers
        negatives_str = ", ".join(map(str, negative_numbers))
        message = f"negatives not allowed: {negatives_str}"
        super().__init__(message)
