"""
String Calculator implementation following TDD methodology.
Python FastAPI backend implementation.

Author: Rakshith Vikramraj
Version: 1.0
"""

import re
from typing import List, Tuple

from .exceptions import NegativeNumberException


class StringCalculator:
    """String Calculator implementation with TDD approach following SOLID principles."""
    
    # Constants for configuration
    DEFAULT_DELIMITERS = [',', '\n']
    CUSTOM_DELIMITER_PREFIX = "//"
    MAX_ALLOWED_NUMBER = 1000
    
    def add(self, numbers: str) -> int:
        """
        Add up all the numbers in a given string.
        
        Args:
            numbers: A string containing numbers separated by delimiters
            
        Returns:
            The sum of all valid numbers in the string
        """
        if self._is_empty(numbers):
            return 0
        
        delimiter, numbers_to_process = self._parse_delimiter(numbers)
        number_list = self._split_numbers(numbers_to_process, delimiter)
        parsed_numbers = self._parse_numbers(number_list)
        
        self._validate_negative_numbers(parsed_numbers)
        
        return self._sum_numbers(parsed_numbers)
    
    def _is_empty(self, numbers: str) -> bool:
        """Check if the input string is empty or None."""
        return not numbers
    
    def _parse_delimiter(self, numbers: str) -> Tuple[str, str]:
        """
        Parse the delimiter from the input string.
        
        Returns:
            Tuple of (delimiter_pattern, numbers_to_process)
        """
        if numbers.startswith(self.CUSTOM_DELIMITER_PREFIX):
            return self._extract_custom_delimiter(numbers)
        else:
            return self._get_default_delimiter_pattern(), numbers
    
    def _extract_custom_delimiter(self, numbers: str) -> Tuple[str, str]:
        """Extract custom delimiter from the input string."""
        delimiter_end = numbers.find('\n')
        if delimiter_end == -1:
            # Malformed custom delimiter, use default
            return self._get_default_delimiter_pattern(), numbers
        
        delimiter_line = numbers[len(self.CUSTOM_DELIMITER_PREFIX):delimiter_end]
        numbers_to_process = numbers[delimiter_end + 1:]
        
        # Check for multiple delimiters: [delim1][delim2][delim3]...
        if self._has_multiple_delimiters(delimiter_line):
            delimiter_pattern = self._build_multiple_delimiter_pattern(delimiter_line)
            return delimiter_pattern, numbers_to_process
        elif self._is_bracket_notation(delimiter_line):
            custom_delimiter = delimiter_line[1:-1]  # Remove brackets
        else:
            custom_delimiter = delimiter_line
        
        # Escape special regex characters for safe splitting
        escaped_delimiter = re.escape(custom_delimiter)
        return escaped_delimiter, numbers_to_process
    
    def _has_multiple_delimiters(self, delimiter_line: str) -> bool:
        """Check if delimiter line contains multiple bracket notations."""
        return delimiter_line.count('[') > 1 and delimiter_line.count(']') > 1
    
    def _build_multiple_delimiter_pattern(self, delimiter_line: str) -> str:
        """Build a regex pattern for multiple delimiters."""
        delimiters = []
        start = 0
        
        while start < len(delimiter_line):
            open_bracket = delimiter_line.find('[', start)
            if open_bracket == -1:
                break
            
            close_bracket = delimiter_line.find(']', open_bracket)
            if close_bracket == -1:
                break
            
            delimiter = delimiter_line[open_bracket + 1:close_bracket]
            escaped_delimiter = re.escape(delimiter)
            delimiters.append(escaped_delimiter)
            start = close_bracket + 1
        
        # Create alternation pattern: (delim1|delim2|delim3)
        return '(' + '|'.join(delimiters) + ')'
    
    def _is_bracket_notation(self, delimiter_line: str) -> bool:
        """Check if delimiter uses bracket notation [delimiter]."""
        return delimiter_line.startswith('[') and delimiter_line.endswith(']')
    
    def _get_default_delimiter_pattern(self) -> str:
        """Get the default delimiter pattern for comma and newline."""
        return '[,\n]'
    
    def _split_numbers(self, numbers_to_process: str, delimiter: str) -> List[str]:
        """Split the numbers string using the specified delimiter."""
        if delimiter == self._get_default_delimiter_pattern():
            # Use default splitting for comma and newline
            normalized_numbers = numbers_to_process.replace('\n', ',')
            return normalized_numbers.split(',')
        else:
            # Use regex splitting for custom delimiters
            return re.split(delimiter, numbers_to_process)
    
    def _parse_numbers(self, number_list: List[str]) -> List[int]:
        """Parse string list into integers, filtering out empty strings and numbers >= 1000."""
        parsed_numbers = []
        for num_str in number_list:
            if self._is_valid_number_string(num_str) and self._is_numeric(num_str):
                num = int(num_str.strip())
                if num < self.MAX_ALLOWED_NUMBER:
                    parsed_numbers.append(num)
        return parsed_numbers
    
    def _is_valid_number_string(self, num_str: str) -> bool:
        """Check if a string represents a valid number."""
        return num_str and num_str.strip()
    
    def _is_numeric(self, num_str: str) -> bool:
        """Check if a string represents a valid integer."""
        try:
            int(num_str.strip())
            return True
        except ValueError:
            return False
    
    def _sum_numbers(self, numbers: List[int]) -> int:
        """Sum all numbers in the list."""
        return sum(numbers)
    
    def _validate_negative_numbers(self, numbers: List[int]) -> None:
        """Raise NegativeNumberException if any negative numbers are found."""
        negative_numbers = [num for num in numbers if num < 0]
        if negative_numbers:
            raise NegativeNumberException(negative_numbers)
