# tests/conftest.py
import pytest
from unittest.mock import Mock, patch
import sys
import os

# Добавляем путь к корневой папке проекта
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture(autouse=True)
def mock_tkinter():
    """Автоматическая фикстура для мока Tkinter"""
    with patch('customtkinter.CTk'), \
         patch('customtkinter.CTkFrame'), \
         patch('customtkinter.CTkLabel'), \
         patch('customtkinter.CTkButton'), \
         patch('customtkinter.CTkEntry'), \
         patch('customtkinter.CTkScrollableFrame'):
        yield

@pytest.fixture
def sample_partner_data():
    """Фикстура с тестовыми данными партнера"""
    return {
        'P_ID': 1,
        'P_Name': 'Test Partner',
        'Director_Name': 'Test Director',
        'Contacts': '+7-999-888-77-66',
        'Rating': 4.5,
        'Address': 'Test Address',
        'INN': 1234567890,
        'Total_Sells': 75000
    }