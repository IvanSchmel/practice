# modules/auth.py
import customtkinter as ctk
from database import Database
from styles import Styles
from config import Config

class LoginWindow:
    def __init__(self, parent, on_success_callback):
        self.parent = parent
        self.on_success = on_success_callback
        self.db = Database()
        
        self.create_widgets()
    
    def create_widgets(self):
        # Основной фрейм
        main_frame = Styles.create_secondary_frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=50, pady=50)
        
        # Логотип
        try:
            logo_image = ctk.CTkImage(light_image="assets/logo.png", size=(200, 100))
            logo_label = ctk.CTkLabel(main_frame, image=logo_image, text="")
            logo_label.pack(pady=20)
        except:
            title_label = ctk.CTkLabel(
                main_frame, 
                text=Config.COMPANY_NAME,
                font=('Segoe UI', 24, 'bold')
            )
            title_label.pack(pady=20)
        
        # Форма входа
        form_frame = ctk.CTkFrame(main_frame, fg_color=Config.COLORS['primary_bg'])
        form_frame.pack(pady=20, padx=100, fill='both', expand=True)
        
        ctk.CTkLabel(form_frame, text="Вход в систему", 
                    font=('Segoe UI', 18, 'bold')).pack(pady=20)
        
        # Поля ввода
        self.login_entry = ctk.CTkEntry(
            form_frame, 
            placeholder_text="Логин",
            width=300,
            height=40,
            font=('Segoe UI', 14)
        )
        self.login_entry.pack(pady=10)
        
        self.password_entry = ctk.CTkEntry(
            form_frame, 
            placeholder_text="Пароль",
            show="*",
            width=300,
            height=40,
            font=('Segoe UI', 14)
        )
        self.password_entry.pack(pady=10)
        
        # Кнопка входа
        login_btn = Styles.create_accent_button(form_frame, "Войти", self.authenticate)
        login_btn.pack(pady=20)
        
        self.error_label = ctk.CTkLabel(form_frame, text="", text_color='red')
        self.error_label.pack()
        
        # Привязка Enter к авторизации
        self.login_entry.bind('<Return>', lambda e: self.authenticate())
        self.password_entry.bind('<Return>', lambda e: self.authenticate())
        
        # Установка фокуса на поле логина
        self.login_entry.focus()
    
    def authenticate(self):
        login = self.login_entry.get()
        password = self.password_entry.get()
        
        if not login or not password:
            self.error_label.configure(text="Заполните все поля")
            return
        
        # Проверка в БД
        query = "SELECT Account_ID, Login FROM DB_Accounts WHERE Login = %s AND Acc_password = %s"
        result = self.db.execute_query(query, (login, password))
        
        if result:
            user_data = {
                'account_id': result[0]['Account_ID'],
                'login': result[0]['Login'],
                'modules': self.db.get_user_modules(result[0]['Account_ID'])
            }
            self.on_success(user_data)
        else:
            self.error_label.configure(text="Неверный логин или пароль")