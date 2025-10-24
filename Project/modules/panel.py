# panel.py
import customtkinter as ctk
import sys
from styles import Styles
from config import Config
from modules.partners import PartnersModule
from modules.employees import EmployeesModule
from modules.production import ProductsModule
from modules.request import RequestsModule
from modules.warehouse import WarehouseModule
from modules.importer import SuppliersModule
from PIL import Image


class Dashboard:
    def __init__(self, parent, user_data):
        self.parent = parent
        self.user_data = user_data
        self.available_modules = user_data['modules']
        
        self.create_layout()
    
    def create_layout(self):
        # Создание сетки
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(1, weight=1)
        
        # Боковая панель навигации
        self.sidebar = Styles.create_secondary_frame(self.parent)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # Основная область контента
        self.main_area = ctk.CTkFrame(self.parent, fg_color=Config.COLORS['primary_bg'])
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        self.create_sidebar()
        self.show_dashboard()
    
    def create_sidebar(self):
        # Заголовок с информацией о пользователе
        user_header = ctk.CTkFrame(self.sidebar, fg_color=Config.COLORS['accent'])
        user_header.pack(fill='x', padx=10, pady=10)
        
        ctk.CTkLabel(user_header, text=f"Пользователь:", 
                    font=('Segoe UI', 12), text_color='white').pack(pady=(10, 0))
        ctk.CTkLabel(user_header, text=f"{self.user_data['login']}", 
                    font=('Segoe UI', 14, 'bold'), text_color='white').pack()
        ctk.CTkLabel(user_header, text=f"ID: {self.user_data['account_id']}", 
                    font=('Segoe UI', 11), text_color='white').pack(pady=(0, 10))
        
        # Логотип
        try:
            logo_image = ctk.CTkImage(light_image=Image.open("assets/logo.png"), size=(64, 64))
            ctk.CTkLabel(self.sidebar, image=logo_image, text="").pack(pady=20)
            print("Изображение есть")
        except:
            ctk.CTkLabel(self.sidebar, text=Config.COMPANY_NAME, 
                        font=('Segoe UI', 16, 'bold')).pack(pady=20)
            print("НЕТ")
        
        # Кнопка дашборда (всегда доступна)
        dashboard_btn = ctk.CTkButton(
            self.sidebar,
            text="Главная страница",
            command=self.show_dashboard,
            fg_color='transparent',
            text_color=Config.COLORS['text'],
            font=('Segoe UI', 14),
            anchor='w',
            height=40
        )
        dashboard_btn.pack(fill='x', padx=10, pady=5)
        
        # Разделитель
        separator = ctk.CTkFrame(self.sidebar, height=2, fg_color='#ddd')
        separator.pack(fill='x', padx=10, pady=10)
        
        # Кнопки модулей (только доступные)
        self.create_module_buttons()
        
        # Кнопка выхода
        logout_btn = ctk.CTkButton(
            self.sidebar,
            text="🚪 Выход",
            command=self.logout,
            fg_color='#ff6b6b',
            hover_color='#e55a5a',
            text_color='white',
            font=('Segoe UI', 14)
        )
        logout_btn.pack(side='bottom', fill='x', padx=10, pady=20)
    
    def create_module_buttons(self):
        """Создать кнопки только для доступных модулей"""
        module_handlers = {
            'partners': self.show_partners,
            'employees': self.show_employees,
            'products': self.show_products,
            'requests': self.show_requests,
            'warehouse': self.show_warehouse,
            'suppliers': self.show_suppliers,
        }
        
        for module in self.available_modules:
            if module in Config.MODULE_NAMES:
                btn = ctk.CTkButton(
                    self.sidebar,
                    text=Config.MODULE_NAMES[module],
                    command=module_handlers[module],
                    fg_color='transparent',
                    text_color=Config.COLORS['text'],
                    font=('Segoe UI', 14),
                    anchor='w',
                    height=40
                )
                btn.pack(fill='x', padx=10, pady=5)
    
    def clear_main_area(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        """Показать главную страницу с заголовком и логотипом"""
        self.clear_main_area()
        
        # Основной контейнер для центрирования содержимого
        center_frame = ctk.CTkFrame(self.main_area, fg_color=Config.COLORS['primary_bg'])
        center_frame.pack(expand=True, fill='both')
        center_frame.grid_rowconfigure(0, weight=1)
        center_frame.grid_rowconfigure(1, weight=0)
        center_frame.grid_rowconfigure(2, weight=1)
        center_frame.grid_columnconfigure(0, weight=1)
        
        # Верхний отступ
        top_space = ctk.CTkFrame(center_frame, fg_color=Config.COLORS['primary_bg'], height=50)
        top_space.grid(row=0, column=0, sticky="nsew")
        
        # Контейнер для заголовка и логотипа
        content_frame = ctk.CTkFrame(center_frame, fg_color=Config.COLORS['primary_bg'])
        content_frame.grid(row=1, column=0, sticky="nsew", pady=20)
        
        # Заголовок
        title_label = ctk.CTkLabel(
            content_frame,
            text="Производственная компания",
            font=('Segoe UI', 32, 'bold'),
            text_color=Config.COLORS['text']
        )
        title_label.pack(pady=(0, 10))
        
        # Подзаголовок с названием компании
        subtitle_label = ctk.CTkLabel(
            content_frame,
            text=Config.COMPANY_NAME,
            font=('Segoe UI', 28, 'bold'),
            text_color=Config.COLORS['accent']
        )
        subtitle_label.pack(pady=(0, 40))
        
        # Логотип (большой размер)
        try:
            logo_image = ctk.CTkImage(light_image=Image.open("assets/logo.png"), size=(400, 400))
            logo_label = ctk.CTkLabel(
                content_frame,
                image=logo_image,
                text=""
            )
            logo_label.pack(pady=20)
        except Exception as e:
            # Если логотип не найден, показываем текстовую версию
            fallback_logo = ctk.CTkLabel(
                content_frame,
                text=Config.COMPANY_NAME,
                font=('Segoe UI', 48, 'bold'),
                text_color=Config.COLORS['accent']
            )
            fallback_logo.pack(pady=50)
            
            # Сообщение о том, что логотип не найден
            logo_message = ctk.CTkLabel(
                content_frame,
                text="Логотип компании",
                font=('Segoe UI', 18),
                text_color='gray'
            )
            logo_message.pack()
        
        # Информация о системе
        info_frame = ctk.CTkFrame(content_frame, fg_color=Config.COLORS['primary_bg'])
        info_frame.pack(pady=40)
        
        system_info = ctk.CTkLabel(
            info_frame,
            text="Система управления производством и продажами",
            font=('Segoe UI', 16),
            text_color='gray'
        )
        system_info.pack()
        
        # Нижний отступ
        bottom_space = ctk.CTkFrame(center_frame, fg_color=Config.COLORS['primary_bg'], height=50)
        bottom_space.grid(row=2, column=0, sticky="nsew")
    
    def show_partners(self):
        self.clear_main_area()
        PartnersModule(self.main_area, self.user_data)
    
    def show_employees(self):
        self.clear_main_area()
        EmployeesModule(self.main_area, self.user_data)
    
    def show_products(self):
        self.clear_main_area()
        ProductsModule(self.main_area, self.user_data)
    
    def show_requests(self):
        self.clear_main_area()
        RequestsModule(self.main_area, self.user_data)
    
    def show_warehouse(self):
        self.clear_main_area()
        WarehouseModule(self.main_area, self.user_data)
    
    def show_suppliers(self):
        self.clear_main_area()
        SuppliersModule(self.main_area, self.user_data)
    
    def logout(self):
        sys.exit(0)