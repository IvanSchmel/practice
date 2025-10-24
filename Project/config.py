# config.py
import customtkinter as ctk

class Config:
    DB_CONFIG = {
        'host': '127.0.0.1',
        'user': 'root',
        'password': 'damn88',
        'database': 'current_db'
    }
    
    APP_TITLE = "Мастер пол - Производственная система"
    COMPANY_NAME = "Мастер пол"
    
    # Цвета из руководства по стилю
    COLORS = {
        'primary_bg': '#FFFFFF',
        'secondary_bg': '#F4E8D3', 
        'accent': '#67BA80',
        'text': '#000000'
    }
    
    # Доступные модули для каждого ID пользователя
    USER_MODULES = {
        1: ['partners', 'employees', 'products', 'requests', 'warehouse', 'suppliers'],  # Админ
        2: ['partners', 'requests'],  # Менеджер 1
        3: ['partners', 'requests'],  # Менеджер 2
        4: ['products', 'warehouse', 'suppliers'],  # Складской рабочий
        5: []  # Наблюдатель
    }
    
    # Русские названия модулей
    MODULE_NAMES = {
        'partners': 'Партнеры',
        'employees': 'Сотрудники', 
        'products': 'Продукция',
        'requests': 'Заявки',
        'warehouse': 'Склад',
        'suppliers': 'Поставщики',
        'reports': 'Отчеты'
    }