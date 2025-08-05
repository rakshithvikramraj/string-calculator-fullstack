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
