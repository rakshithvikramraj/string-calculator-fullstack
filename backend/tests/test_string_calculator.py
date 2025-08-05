"""
String Calculator Kata - Test Suite
Test-Driven Development implementation following strict TDD methodology.

Author: Rakshith Vikramraj
"""

import pytest
from app.string_calculator import StringCalculator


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
