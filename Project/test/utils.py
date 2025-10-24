# tests/unit/test_utils.py
import pytest
from datetime import datetime
import re

class TestUtils:
    """Тесты для утилитарных функций"""
    
    def test_phone_regex_patterns(self):
        """Тест регулярных выражений для телефонов"""
        # Российские номера в разных форматах
        test_phones = [
            "+7 (123) 456-78-90",
            "8 (123) 456-78-90", 
            "81234567890",
            "8-123-456-78-90",
            "+7-123-456-78-90",
            "7-123-456-78-90"
        ]
        
        patterns = [
            r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]',
            r'8[\-\s]?\(?\d{3}\)?[\-\s]?\d{3}[\-\s]?\d{2}[\-\s]?\d{2}',
            r'7[\-\s]?\(?\d{3}\)?[\-\s]?\d{3}[\-\s]?\d{2}[\-\s]?\d{2}'
        ]
        
        for phone in test_phones:
            matches = False
            for pattern in patterns:
                if re.findall(pattern, phone):
                    matches = True
                    break
            assert matches, f"Телефон {phone} не соответствует ни одному шаблону"