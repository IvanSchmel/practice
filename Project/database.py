# database.py
import mysql.connector
from mysql.connector import Error
from config import Config

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(**Config.DB_CONFIG)
            #print("Успешное подключение к БД")
        except Error as e:
            print(f"Ошибка подключения: {e}")
    
    def execute_query(self, query, params=None):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            result = cursor.fetchall()
            cursor.close()
            return result
        except Error as e:
            print(f"Ошибка запроса: {e}")
            return None
    
    def execute_update(self, query, params=None):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"Ошибка обновления: {e}")
            return False
    
    def get_user_modules(self, account_id):
        """Получить доступные модули для пользователя по ID"""
        return Config.USER_MODULES.get(account_id, [])