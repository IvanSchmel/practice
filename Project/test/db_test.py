# tests/unit/test_database.py
import pytest
import mysql.connector
from unittest.mock import Mock, patch, MagicMock
from database import Database
from config import Config

class TestDatabase:
    
    @pytest.fixture
    def mock_db_connection(self):
        """Фикстура для мока соединения с БД"""
        with patch('mysql.connector.connect') as mock_connect:
            mock_conn = Mock()
            mock_cursor = Mock()
            mock_connect.return_value = mock_conn
            mock_conn.cursor.return_value = mock_cursor
            mock_conn.is_connected.return_value = True
            yield mock_connect, mock_conn, mock_cursor
    
    def test_execute_query_success(self, mock_db_connection):
        mock_connect, mock_conn, mock_cursor = mock_db_connection
        
        expected_result = [{'id': 1, 'name': 'Test'}]
        mock_cursor.fetchall.return_value = expected_result
        
        db = Database()
        result = db.execute_query("SELECT * FROM test")
        
        mock_cursor.execute.assert_called_once_with("SELECT * FROM test", ())
        assert result == expected_result
    
    # Негативный
    def test_execute_query_error(self, mock_db_connection):
        """Тест обработки ошибки при выполнении запроса"""
        mock_connect, mock_conn, mock_cursor = mock_db_connection
        
        
        mock_cursor.execute.side_effect = mysql.connector.Error("Test error")
        
        db = Database()
        result = db.execute_query("SELECT * FROM test")
        
        assert result is None
    #Негативный
    def test_execute_update_error(self, mock_db_connection):
        """Тест ошибки при выполнении update запроса"""
        mock_connect, mock_conn, mock_cursor = mock_db_connection
        
        mock_cursor.execute.side_effect = mysql.connector.Error("Update error")
        
        db = Database()
        result = db.execute_update("UPDATE test SET name = %s", ('new_name',))
        
        assert result is False
    
    def test_get_user_modules(self):
        """Тест получения модулей пользователя"""
        db = Database()
        
        
        modules = db.get_user_modules(1)
        expected_modules = ['partners', 'employees', 'products', 'requests', 'warehouse', 'suppliers']
        assert modules == expected_modules
        
        
        modules = db.get_user_modules(2)
        expected_modules = ['partners', 'requests']
        assert modules == expected_modules
    
    #Негативный
    def test_non_existing_user(self):
        db = Database()
        
        modules = db.get_user_modules(999)
        assert modules == []