# main.py
import customtkinter as ctk
from config import Config
from styles import Styles
from modules.auth import LoginWindow
from modules.panel import Dashboard

class ProductionApp:
    def __init__(self):
        Styles.configure_app()
        
        self.root = ctk.CTk()
        self.root.title(Config.APP_TITLE)
        self.root.geometry("1200x700")
        
        try:
            self.root.iconbitmap("assets/icon.ico")
            print("Иконка загружена")
        except:
            pass
            print("Иконки НЕТ")

        self.show_login()
        
    def show_login(self):
        """Показать окно авторизации"""
        # Очищаем текущее окно
        for widget in self.root.winfo_children():
            widget.destroy()
        
        LoginWindow(self.root, self.on_login_success)
    
    def on_login_success(self, user_data):
        """Обработка успешной авторизации"""
        # Очистить текущее окно
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Показать главную панель
        Dashboard(parent=self.root,user_data=user_data)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ProductionApp()
    app.run()