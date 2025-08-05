"""
String Calculator Kata - Test Suite
Test-Driven Development implementation following strict TDD methodology.

Author: Rakshith Vikramraj
"""

import pytest
from app.string_calculator import StringCalculator
from app.exceptions import NegativeNumberException


class TestStringCalculator:
    """Test suite for String Calculator Kata - organized by iterations."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.calculator = StringCalculator()
    
    # =============================================================================
    # ITERATION 0: Setup & Basic Structure
    # =============================================================================
    
    def test_empty_placeholder(self):
        """Placeholder test to ensure test framework is working."""
        assert True
    
    def test_string_calculator_class_exists(self):
        """Verify StringCalculator class exists and can be instantiated."""
        calculator = StringCalculator()
        assert calculator is not None
    
    def test_add_method_exists(self):
        """Verify add method exists in StringCalculator class."""
        assert hasattr(self.calculator, 'add')
        assert callable(getattr(self.calculator, 'add'))

    # =============================================================================
    # ITERATION 1: Basic Functionality
    # =============================================================================
    
    def test_add_should_return_zero_for_empty_string(self):
        """Empty string should return 0."""
        result = self.calculator.add("")
        assert result == 0
    
    def test_add_should_handle_single_number(self):
        """Single number should return that number."""
        result = self.calculator.add("1")
        assert result == 1
    
    def test_add_should_handle_two_numbers(self):
        """Two comma-separated numbers should return their sum."""
        result = self.calculator.add("1,2")
        assert result == 3

    # =============================================================================
    # ITERATION 2: Unknown Amount of Numbers
    # =============================================================================
    
    def test_add_should_handle_multiple_numbers(self):
        """Handle multiple comma-separated numbers."""
        result = self.calculator.add("1,2,3,4,5,6")
        assert result == 21
    
    def test_add_should_handle_many_numbers(self):
        """Handle many comma-separated numbers."""
        result = self.calculator.add("1,2,3,4,5,6,7,8,9,10")
        assert result == 55
    
    # =============================================================================
    # ITERATION 3: Newline Delimiters
    # =============================================================================
    
    def test_add_should_handle_newlines_between_numbers(self):
        """Handle newlines mixed with commas as delimiters."""
        result = self.calculator.add("1\n2,3")
        assert result == 6
    
    def test_add_should_handle_only_newlines(self):
        """Handle only newlines as delimiters."""
        result = self.calculator.add("1\n2\n3")
        assert result == 6
    
    def test_add_should_handle_mixed_delimiters(self):
        """Handle complex mixed comma and newline delimiters."""
        result = self.calculator.add("1,2\n3,4\n5")
        assert result == 15

    # =============================================================================
    # ITERATION 4: Custom Delimiters
    # =============================================================================
    
    def test_add_should_handle_custom_delimiter(self):
        """Handle custom delimiter specified with //[delimiter]\\n format."""
        result = self.calculator.add("//[;]\n1;2;3")
        assert result == 6
    
    def test_add_should_handle_custom_delimiter_with_multiple_numbers(self):
        """Handle custom delimiter with multiple numbers."""
        result = self.calculator.add("//[|]\n1|2|3|4|5")
        assert result == 15
    
    def test_add_should_handle_custom_delimiter_with_single_number(self):
        """Handle custom delimiter with single number."""
        result = self.calculator.add("//[*]\n5")
        assert result == 5
    
    def test_add_should_still_support_default_delimiters_when_no_custom_delimiter(self):
        """Ensure backward compatibility with default delimiters."""
        result = self.calculator.add("1,2\n3")
        assert result == 6
    
    def test_add_should_handle_complex_delimiter_pattern(self):
        """Handle complex delimiter patterns with bracket notation."""
        result = self.calculator.add("//[***]\n1***2***3")
        assert result == 6
    
    def test_add_should_handle_delimiter_with_special_characters(self):
        """Handle delimiters with special regex characters."""
        result = self.calculator.add("//[.]\n1.2.3")
        assert result == 6

    # =============================================================================
    # ITERATION 5: Negative Number Validation
    # =============================================================================
    
    def test_add_should_raise_exception_for_negative_numbers(self):
        """Negative numbers should raise NegativeNumberException."""
        with pytest.raises(NegativeNumberException):
            self.calculator.add("-1,2,3")
    
    def test_add_should_raise_exception_for_multiple_negative_numbers(self):
        """Multiple negative numbers should raise NegativeNumberException."""
        with pytest.raises(NegativeNumberException):
            self.calculator.add("1,-2,-3,4")
    
    def test_add_should_raise_exception_for_negative_numbers_with_custom_delimiter(self):
        """Negative numbers with custom delimiter should raise NegativeNumberException."""
        with pytest.raises(NegativeNumberException):
            self.calculator.add("//[;]\n-1;2;-3")
    
    # =============================================================================
    # ITERATION 6: Number Filtering (>= 1000)
    # =============================================================================
    
    def test_add_should_ignore_numbers_bigger_than_1000(self):
        """Numbers >= 1000 should be ignored in sum calculation."""
        result = self.calculator.add("1,1000,2")
        assert result == 3
    
    def test_add_should_ignore_multiple_numbers_bigger_than_1000(self):
        """Multiple numbers >= 1000 should be ignored."""
        result = self.calculator.add("1,1000,2,2000,3")
        assert result == 6
    
    def test_add_should_ignore_large_numbers_with_custom_delimiter(self):
        """Large numbers with custom delimiter should be ignored."""
        result = self.calculator.add("//[;]\n1;1000;2;3000;3")
        assert result == 6
    
    def test_add_should_ignore_large_numbers_with_complex_delimiter(self):
        """Large numbers with complex delimiter should be ignored."""
        result = self.calculator.add("//[***]\n1***1000***2***5000***3")
        assert result == 6

    # =============================================================================
    # ITERATION 7: Multi-Character Delimiters
    # =============================================================================
    
    def test_add_should_handle_very_long_delimiter(self):
        """Handle very long multi-character delimiters."""
        result = self.calculator.add("//[DELIMITER]\n1DELIMITER2DELIMITER3")
        assert result == 6
    
    def test_add_should_handle_delimiter_with_numbers_correctly(self):
        """Handle delimiters that contain numbers."""
        result = self.calculator.add("//[12]\n112212312")
        assert result == 6  # "112212312" split by "12" -> ["1", "2", "3", ""] = 1+2+3 = 6

    # =============================================================================
    # ITERATION 8: Multiple Delimiters
    # =============================================================================
    
    def test_add_should_handle_multiple_delimiters(self):
        """Handle multiple delimiters specified as //[delim1][delim2]\\n."""
        result = self.calculator.add("//[*][%]\n1*2%3")
        assert result == 6
    
    def test_add_should_handle_multiple_delimiters_with_more_numbers(self):
        """Handle multiple delimiters with extended usage."""
        result = self.calculator.add("//[*][%]\n1*2%3*4%5")
        assert result == 15
    
    def test_add_should_handle_three_delimiters(self):
        """Handle three different delimiters."""
        result = self.calculator.add("//[*][%][#]\n1*2%3#4")
        assert result == 10
    
    def test_add_should_handle_multiple_multi_character_delimiters(self):
        """Handle multiple multi-character delimiters."""
        result = self.calculator.add("//[***][%%%]\n1***2%%%3")
        assert result == 6
    
    def test_add_should_handle_multiple_delimiters_with_complex_patterns(self):
        """Handle multiple delimiters with complex patterns."""
        result = self.calculator.add("//[abc][xyz]\n1abc2xyz3abc4")
        assert result == 10
    
    # =============================================================================
    # ITERATION 9: Advanced Multiple Multi-Character Delimiters & Edge Cases
    # =============================================================================
    
    def test_add_should_handle_multiple_long_delimiters(self):
        """Handle multiple very long multi-character delimiters."""
        result = self.calculator.add("//[DELIMITER][SEPARATOR]\n1DELIMITER2SEPARATOR3")
        assert result == 6
    
    def test_add_should_handle_multiple_very_long_delimiters(self):
        """Handle multiple extremely long delimiters."""
        result = self.calculator.add("//[VERYLONGDELIMITER][ANOTHERLONGDELIMITER]\n1VERYLONGDELIMITER2ANOTHERLONGDELIMITER3")
        assert result == 6
    
    def test_add_should_handle_multiple_delimiters_with_special_characters(self):
        """Handle multiple delimiters with special regex characters."""
        result = self.calculator.add("//[.][+]\n1.2+3")
        assert result == 6
    
    def test_add_should_handle_multiple_delimiters_with_spaces(self):
        """Handle multiple delimiters that contain spaces."""
        result = self.calculator.add("//[ ][ | ]\n1 2 | 3")
        assert result == 6
    
    def test_add_should_handle_multiple_delimiters_with_numbers_and_negatives(self):
        """Handle multiple delimiters with numbers and negative validation."""
        with pytest.raises(NegativeNumberException):
            self.calculator.add("//[123][456]\n1123-2456-3")
    
    def test_add_should_handle_four_long_delimiters(self):
        """Handle four different long delimiters."""
        result = self.calculator.add("//[FIRST][SECOND][THIRD][FOURTH]\n1FIRST2SECOND3THIRD4FOURTH5")
        assert result == 15
