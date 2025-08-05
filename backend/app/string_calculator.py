"""
String Calculator implementation following TDD methodology.
Python FastAPI backend implementation.

Author: Rakshith Vikramraj
Version: 1.0
"""


class StringCalculator:
    """String Calculator implementation with TDD approach."""
    
    def add(self, numbers: str) -> int:
        """
        Add up all the numbers in a given string.
        
        Args:
            numbers: A string containing numbers separated by delimiters
            
        Returns:
            The sum of all valid numbers in the string
        """
        if not numbers:
            return 0
        
        # Split by comma and sum the numbers
        number_list = numbers.split(',')
        total = 0
        for num_str in number_list:
            if num_str.strip():
                total += int(num_str.strip())
        
        return total
