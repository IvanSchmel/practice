# tests/unit/test_auth.py
import pytest
from unittest.mock import Mock, patch, MagicMock
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

class TestAuth:
    
    def test_get_user_modules_call(self):
        with patch('customtkinter.CTk'), \
             patch('customtkinter.CTkFrame'), \
             patch('customtkinter.CTkLabel'), \
             patch('customtkinter.CTkEntry'), \
             patch('customtkinter.CTkButton'), \
             patch('customtkinter.CTkImage'):
            
            from modules.auth import LoginWindow
            
            mock_parent = Mock()
            mock_callback = Mock()
            
            with patch('modules.auth.Database') as mock_db_class:
                mock_db = Mock()
                mock_db_class.return_value = mock_db
                mock_db.get_user_modules.return_value = ['partners', 'requests']
                
                auth = LoginWindow(mock_parent, mock_callback)
                auth.db = mock_db
                auth.login_entry = Mock()
                auth.password_entry = Mock()
                auth.error_label = Mock()
                
                auth.login_entry.get.return_value = 'test_user'
                auth.password_entry.get.return_value = 'password123'
                mock_db.execute_query.return_value = [{'Account_ID': 1, 'Login': 'test_user'}]
                
                auth.authenticate()
                
                mock_db.get_user_modules.assert_called_once_with(1)