# modules/partners.py
import customtkinter as ctk
from tkinter import messagebox
import re
from database import Database
from styles import Styles
from config import Config
from datetime import datetime

class PartnersModule:
    def __init__(self, parent, user_data):
        self.parent = parent
        self.user_data = user_data
        self.db = Database()
        self.partners_data = []
        
        self.create_widgets()
        self.load_partners()
    
    def create_widgets(self):
        # Основной контейнер с прокруткой
        self.main_frame = ctk.CTkScrollableFrame(self.parent, fg_color=Config.COLORS['primary_bg'])
        self.main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Заголовок и кнопки управления
        header_frame = ctk.CTkFrame(self.main_frame, fg_color=Config.COLORS['primary_bg'])
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Учет партнеров", 
                    font=('Segoe UI', 24, 'bold')).pack(side='left')
        
        # Кнопки управления
        btn_frame = ctk.CTkFrame(header_frame, fg_color=Config.COLORS['primary_bg'])
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Добавить партнера", self.add_partner).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_partners).pack(side='left', padx=5)
        
        # Контейнер для карточек
        self.cards_container = ctk.CTkFrame(self.main_frame, fg_color=Config.COLORS['primary_bg'])
        self.cards_container.pack(fill='both', expand=True, padx=20, pady=10)
    
    def load_partners(self):
        """Загрузка данных о партнерах из базы данных"""
        # Очищаем контейнер карточек
        for widget in self.cards_container.winfo_children():
            widget.destroy()
        
        # Запрос к базе данных с суммой ВСЕХ продаж партнера
        query = """
        SELECT 
            p.P_ID,
            p.P_Name,
            p.Director_Name,
            p.Contacts,
            p.Rating,
            p.Address,
            p.INN,
            COALESCE(SUM(ph.Total_Sells), 0) as Total_Sells  -- СУММА всех продаж
        FROM Partner p
        LEFT JOIN Partner_History ph ON p.P_ID = ph.Partner_ID
        GROUP BY p.P_ID, p.P_Name, p.Director_Name, p.Contacts, p.Rating, p.Address, p.INN
        ORDER BY p.P_Name
        """
        
        self.partners_data = self.db.execute_query(query) or []
        
        if not self.partners_data:
            # Показываем сообщение, если нет данных
            no_data_label = ctk.CTkLabel(
                self.cards_container, 
                text="Нет данных о партнерах",
                font=('Segoe UI', 16),
                text_color='gray'
            )
            no_data_label.pack(pady=50)
            return
        
        # Создаем карточки для каждого партнера
        self.create_partner_cards()
    
    def create_partner_cards(self):
        """Создание карточек партнеров (одна карточка на строку)"""
        for i, partner in enumerate(self.partners_data):
            # Создаем карточку партнера
            card_frame = self.create_partner_card(partner)
            
            # Размещаем одну карточку на строку
            card_frame.pack(fill='x', padx=5, pady=5)
    
    def create_partner_card(self, partner):
        """Создание одной карточки партнера по макету"""
        # Основной фрейм карточки - БЕЛЫЙ, без закруглений
        card_frame = ctk.CTkFrame(
            self.cards_container,
            fg_color=Config.COLORS['primary_bg'],  # Белый цвет
            corner_radius=0,  # Без закруглений
            border_width=1,
            border_color='#ddd',
            height=80  # Фиксированная высота
        )
        
        # Привязываем обработчик клика для редактирования
        card_frame.bind("<Button-1>", lambda e, p=partner: self.edit_partner(p))
        
        # Внутренний фрейм для содержимого
        inner_frame = ctk.CTkFrame(card_frame, fg_color=Config.COLORS['primary_bg'])
        inner_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        # Первая строка: Наименование партнера и Скидка
        first_row = ctk.CTkFrame(inner_frame, fg_color=Config.COLORS['primary_bg'])
        first_row.pack(fill='x', pady=(0, 5))
        
        # Наименование партнера (слева)
        name_label = ctk.CTkLabel(
            first_row,
            text=f"{partner['P_Name']}",
            font=('Segoe UI', 14, 'bold')
        )
        name_label.pack(side='left')
        
        # Скидка (справа) - рассчитывается от общей суммы всех продаж
        total_sales = partner.get('Total_Sells', 0)
        discount = self.calculate_discount(total_sales)
        discount_label = ctk.CTkLabel(
            first_row,
            text=f"Скидка: {discount}%",
            font=('Segoe UI', 14, 'bold'),
            text_color=Config.COLORS['accent']
        )
        discount_label.pack(side='right')
        
        # Вторая строка: Директор
        second_row = ctk.CTkFrame(inner_frame, fg_color=Config.COLORS['primary_bg'])
        second_row.pack(fill='x', pady=2)
        
        director_label = ctk.CTkLabel(
            second_row,
            text=f"Директор: {partner.get('Director_Name', 'Не указан')}",
            font=('Segoe UI', 12)
        )
        director_label.pack(side='left')
        
        # Третья строка: Телефон и Рейтинг
        third_row = ctk.CTkFrame(inner_frame, fg_color=Config.COLORS['primary_bg'])
        third_row.pack(fill='x', pady=2)
        
        # Телефон (слева)
        contacts = partner.get('Contacts', '')
        phone = self.extract_phone(contacts)
        phone_label = ctk.CTkLabel(
            third_row,
            text=f"Телефон: {phone}",
            font=('Segoe UI', 12)
        )
        phone_label.pack(side='left')
        
        # Рейтинг (справа) - только число
        rating = partner.get('Rating', 0)
        rating_label = ctk.CTkLabel(
            third_row,
            text=f"Рейтинг: {rating:.1f}",
            font=('Segoe UI', 12)
        )
        rating_label.pack(side='right')
        
        # Четвертая строка: Общий объем продаж
        fourth_row = ctk.CTkFrame(inner_frame, fg_color=Config.COLORS['primary_bg'])
        fourth_row.pack(fill='x', pady=2)
        
        total_sales_label = ctk.CTkLabel(
            fourth_row,
            text=f"Общий объем продаж: {total_sales:,} руб",
            font=('Segoe UI', 11),
            text_color='gray'
        )
        total_sales_label.pack(side='left')
        
        return card_frame
    
    def calculate_discount(self, total_sales):
        """Расчет скидки на основе ОБЩЕГО объема всех продаж партнера"""
        if total_sales >= 300000:
            return 15
        elif total_sales >= 50000:
            return 10
        elif total_sales >= 10000:
            return 5
        else:
            return 0
    
    def extract_phone(self, contacts):
        """Извлечение телефона из контактов"""
        if not contacts:
            return "Не указан"
        
        # Ищем телефонные номера в различных форматах
        phone_patterns = [
            r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]',  # Международный формат
            r'8[\-\s]?\(?\d{3}\)?[\-\s]?\d{3}[\-\s]?\d{2}[\-\s]?\d{2}',  # Российский формат
            r'7[\-\s]?\(?\d{3}\)?[\-\s]?\d{3}[\-\s]?\d{2}[\-\s]?\d{2}'   # Российский формат с +7
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, contacts)
            if phones:
                return phones[0]
        
        # Если телефон не найден, возвращаем первую часть контактов
        return contacts.split(',')[0] if ',' in contacts else contacts
    
    def add_partner(self):
        """Добавление нового партнера"""
        self.partner_dialog("Добавить партнера")
    
    def edit_partner(self, partner):
        """Редактирование партнера при клике на карточку"""
        self.partner_dialog("Редактировать партнера", partner)
    
    def delete_partner(self, partner):
        """Удаление партнера"""
        partner_name = partner['P_Name']
        if messagebox.askyesno("Подтверждение", 
                             f"Вы уверены, что хотите удалить партнера '{partner_name}'?"):
            
            query = "DELETE FROM Partner WHERE P_ID = %s"
            if self.db.execute_update(query, (partner['P_ID'],)):
                messagebox.showinfo("Успех", "Партнер удален")
                self.load_partners()  # Перезагружаем список
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить партнера")
    
    def partner_dialog(self, title, partner=None):
        """Диалоговое окно для добавления/редактирования партнера"""
        dialog = ctk.CTkToplevel(self.parent)
        dialog.title(title)
        dialog.geometry("600x600")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # Создаем вкладки
        notebook = ctk.CTkTabview(dialog)
        notebook.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Вкладка основной информации
        info_tab = notebook.add("Основная информация")
        # Вкладка истории продаж
        history_tab = notebook.add("История продаж")
        
        # Заполняем вкладку основной информации
        self.create_info_tab(info_tab, partner, dialog)
        
        # Заполняем вкладку истории продаж
        self.create_history_tab(history_tab, partner)
        
        # Устанавливаем первую вкладку активной
        notebook.set("Основная информация")
    
    def create_info_tab(self, parent, partner, dialog):
        """Создание вкладки с основной информацией о партнере"""
        ctk.CTkLabel(parent, text="Основная информация", 
                    font=('Segoe UI', 16, 'bold')).pack(pady=10)
        
        # Scrollable form
        form_frame = ctk.CTkScrollableFrame(parent)
        form_frame.pack(fill='both', expand=True, pady=10)
        
        # Поля формы (без типа партнера)
        fields = [
            ("Наименование*", "P_Name", "text"),
            ("Директор*", "Director_Name", "text"),
            ("Контакты*", "Contacts", "text"),
            ("Рейтинг (0-5)", "Rating", "number"),
            ("Адрес", "Address", "text"),
            ("ИНН", "INN", "number"),
            ("Логотип", "Logo", "text"),
            ("Места продаж", "Sell_Place", "text")
        ]
        
        entries = {}
        
        for i, (label, field, field_type) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label, font=('Segoe UI', 12)).grid(
                row=i, column=0, sticky='w', padx=10, pady=8
            )
            
            if field_type == 'number':
                entry = ctk.CTkEntry(form_frame, width=300)
            else:
                entry = ctk.CTkEntry(form_frame, width=300)
            
            entry.grid(row=i, column=1, sticky='ew', padx=10, pady=8)
            entries[field] = entry
        
        # Заполняем данные если редактирование
        if partner:
            for field, entry in entries.items():
                if field in partner and partner[field] is not None:
                    entry.delete(0, 'end')
                    entry.insert(0, str(partner[field]))
        
        # Кнопки
        btn_frame = ctk.CTkFrame(parent)
        btn_frame.pack(pady=10)
        
        Styles.create_accent_button(btn_frame, "Сохранить", 
                                  lambda: self.save_partner(entries, partner, dialog)).pack(side='left', padx=5)
        
        # Кнопка удаления только при редактировании
        if partner:
            delete_btn = ctk.CTkButton(
                btn_frame,
                text="Удалить",
                command=lambda: self.delete_partner_dialog(partner, dialog),
                fg_color='#ff6b6b',
                hover_color='#e55a5a'
            )
            delete_btn.pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Отмена", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    
    def create_history_tab(self, parent, partner):
        """Создание вкладки с историей продаж партнера"""
        if not partner:
            ctk.CTkLabel(parent, text="Сначала сохраните партнера для работы с историей", 
                        font=('Segoe UI', 14), text_color='gray').pack(pady=50)
            return
        
        # Заголовок с общей информацией
        header_frame = ctk.CTkFrame(parent)
        header_frame.pack(fill='x', padx=10, pady=10)
        
        # Получаем общую сумму всех продаж партнера
        total_sales_query = "SELECT COALESCE(SUM(Total_Sells), 0) as Total FROM Partner_History WHERE Partner_ID = %s"
        total_sales_result = self.db.execute_query(total_sales_query, (partner['P_ID'],))
        total_sales = total_sales_result[0]['Total'] if total_sales_result else 0
        current_discount = self.calculate_discount(total_sales)
        
        info_frame = ctk.CTkFrame(header_frame, fg_color=Config.COLORS['secondary_bg'])
        info_frame.pack(fill='x', pady=5)
        
        ctk.CTkLabel(info_frame, 
                    text=f"Общий объем продаж: {total_sales:,} руб | Текущая скидка: {current_discount}%",
                    font=('Segoe UI', 12, 'bold')).pack(pady=5)
        
        # Кнопка добавления записи истории
        btn_frame = ctk.CTkFrame(header_frame)
        btn_frame.pack(fill='x', pady=5)
        
        Styles.create_accent_button(btn_frame, "Добавить запись", 
                                  lambda: self.add_history_record(partner)).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", 
                     command=lambda: self.load_history_data(partner)).pack(side='left', padx=5)
        
        # Таблица истории продаж
        table_frame = ctk.CTkFrame(parent)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Создаем Treeview для отображения истории
        from tkinter import ttk
        
        columns = ('ID', 'Дата', 'Объем продаж (руб)', 'Накопительная сумма', 'Скидка на момент')
        self.history_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        
        # Настройка колонок
        column_widths = [50, 100, 150, 150, 120]
        for col, width in zip(columns, column_widths):
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=width)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки управления историей
        history_actions_frame = ctk.CTkFrame(parent)
        history_actions_frame.pack(fill='x', padx=10, pady=10)
        
        ctk.CTkButton(history_actions_frame, text="Редактировать", 
                     command=lambda: self.edit_history_record(partner)).pack(side='left', padx=5)
        ctk.CTkButton(history_actions_frame, text="Удалить", 
                     command=lambda: self.delete_history_record(partner)).pack(side='left', padx=5)
        
        # Загружаем данные истории
        self.load_history_data(partner)
    
    def load_history_data(self, partner):
        """Загрузка данных истории продаж для партнера"""
        # Очищаем таблицу
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Запрос с накопительной суммой
        query = """
        SELECT 
            Hist_ID, 
            Part_Date, 
            Total_Sells,
            (SELECT SUM(Total_Sells) 
             FROM Partner_History ph2 
             WHERE ph2.Partner_ID = ph.Partner_ID 
             AND ph2.Part_Date <= ph.Part_Date) as Cumulative_Sum
        FROM Partner_History ph
        WHERE Partner_ID = %s 
        ORDER BY Part_Date ASC
        """
        
        history_data = self.db.execute_query(query, (partner['P_ID'],)) or []
        
        for record in history_data:
            cumulative_sum = record['Cumulative_Sum'] or record['Total_Sells']
            discount_at_time = self.calculate_discount(cumulative_sum)
            
            self.history_tree.insert('', 'end', values=(
                record['Hist_ID'],
                record['Part_Date'].strftime('%Y-%m-%d'),
                f"{record['Total_Sells']:,}",
                f"{cumulative_sum:,}",
                f"{discount_at_time}%"
            ))
    
    def add_history_record(self, partner):
        """Добавление новой записи в историю продаж"""
        self.history_dialog("Добавить запись истории", partner)
    
    def edit_history_record(self, partner):
        """Редактирование выбранной записи истории"""
        selected = self.history_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите запись для редактирования")
            return
        
        record_id = self.history_tree.item(selected[0])['values'][0]
        
        # Получаем данные записи
        query = "SELECT * FROM Partner_History WHERE Hist_ID = %s"
        record_data = self.db.execute_query(query, (record_id,))
        
        if record_data:
            self.history_dialog("Редактировать запись истории", partner, record_data[0])
    
    def delete_history_record(self, partner):
        """Удаление выбранной записи истории"""
        selected = self.history_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите запись для удаления")
            return
        
        record_id = self.history_tree.item(selected[0])['values'][0]
        record_date = self.history_tree.item(selected[0])['values'][1]
        
        if messagebox.askyesno("Подтверждение", 
                             f"Удалить запись от {record_date}?"):
            query = "DELETE FROM Partner_History WHERE Hist_ID = %s"
            if self.db.execute_update(query, (record_id,)):
                messagebox.showinfo("Успех", "Запись удалена")
                self.load_history_data(partner)
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить запись")
    
    def history_dialog(self, title, partner, history_record=None):
        """Диалоговое окно для добавления/редактирования истории"""
        dialog = ctk.CTkToplevel(self.parent)
        dialog.title(title)
        dialog.geometry("400x300")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        main_frame = ctk.CTkFrame(dialog)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text=title, font=('Segoe UI', 16, 'bold')).pack(pady=10)
        
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(fill='both', expand=True, pady=10)
        
        # Дата
        ctk.CTkLabel(form_frame, text="Дата", font=('Segoe UI', 12)).grid(
            row=0, column=0, sticky='w', padx=10, pady=10
        )
        date_entry = ctk.CTkEntry(form_frame, width=250, placeholder_text="ГГГГ-ММ-ДД")
        date_entry.grid(row=0, column=1, sticky='ew', padx=10, pady=10)
        
        # Объем продаж
        ctk.CTkLabel(form_frame, text="Объем продаж (руб)", font=('Segoe UI', 12)).grid(
            row=1, column=0, sticky='w', padx=10, pady=10
        )
        sales_entry = ctk.CTkEntry(form_frame, width=250)
        sales_entry.grid(row=1, column=1, sticky='ew', padx=10, pady=10)
        
        # Заполняем данные если редактирование
        if history_record:
            date_entry.insert(0, history_record['Part_Date'].strftime('%Y-%m-%d'))
            sales_entry.insert(0, str(history_record['Total_Sells']))
        else:
            # По умолчанию текущая дата
            date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Информация о текущей общей скидке
        total_sales_query = "SELECT COALESCE(SUM(Total_Sells), 0) as Total FROM Partner_History WHERE Partner_ID = %s"
        total_sales_result = self.db.execute_query(total_sales_query, (partner['P_ID'],))
        current_total_sales = total_sales_result[0]['Total'] if total_sales_result else 0
        current_discount = self.calculate_discount(current_total_sales)
        
        current_info_label = ctk.CTkLabel(form_frame, 
                                         text=f"Текущий общий объем: {current_total_sales:,} руб | Скидка: {current_discount}%",
                                         font=('Segoe UI', 11))
        current_info_label.grid(row=2, column=0, columnspan=2, pady=5)
        
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        Styles.create_accent_button(btn_frame, "Сохранить", 
                                  lambda: self.save_history_record(
                                      partner, history_record, date_entry, sales_entry, dialog
                                  )).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Отмена", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    
    def save_history_record(self, partner, history_record, date_entry, sales_entry, dialog):
        """Сохранение записи истории"""
        try:
            date_str = date_entry.get().strip()
            sales = int(sales_entry.get() or 0)
            
            # Проверка даты
            try:
                datetime.strptime(date_str, '%Y-%m-%d')
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат даты. Используйте ГГГГ-ММ-ДД")
                return
            
            if sales < 0:
                messagebox.showerror("Ошибка", "Объем продаж не может быть отрицательным")
                return
            
            if history_record:  # Обновление
                query = """UPDATE Partner_History SET Part_Date=%s, Total_Sells=%s 
                          WHERE Hist_ID=%s"""
                params = (date_str, sales, history_record['Hist_ID'])
            else:  # Добавление
                query = """INSERT INTO Partner_History (Partner_ID, Part_Date, Total_Sells) 
                          VALUES (%s, %s, %s)"""
                params = (partner['P_ID'], date_str, sales)
            
            if self.db.execute_update(query, params):
                messagebox.showinfo("Успех", "Данные сохранены")
                dialog.destroy()
                # Обновляем данные в родительском окне
                self.load_history_data(partner)
            else:
                messagebox.showerror("Ошибка", "Не удалось сохранить данные")
                
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте правильность числовых данных")
    
    def delete_partner_dialog(self, partner, dialog):
        """Удаление партнера из диалогового окна"""
        partner_name = partner['P_Name']
        if messagebox.askyesno("Подтверждение", 
                             f"Вы уверены, что хотите удалить партнера '{partner_name}'?"):
            
            query = "DELETE FROM Partner WHERE P_ID = %s"
            if self.db.execute_update(query, (partner['P_ID'],)):
                messagebox.showinfo("Успех", "Партнер удален")
                dialog.destroy()
                self.load_partners()  # Перезагружаем список
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить партнера")
    
    def save_partner(self, entries, partner, dialog):
        """Сохранение партнера"""
        try:
            # Проверка обязательных полей
            required_fields = ['P_Name', 'Director_Name', 'Contacts']
            for field in required_fields:
                if not entries[field].get().strip():
                    messagebox.showerror("Ошибка", f"Поле '{field}' обязательно для заполнения")
                    return
            
            data = {
                'P_Name': entries['P_Name'].get().strip(),
                'Director_Name': entries['Director_Name'].get().strip(),
                'Contacts': entries['Contacts'].get().strip(),
                'Rating': float(entries['Rating'].get() or 0),
                'Address': entries['Address'].get().strip(),
                'INN': int(entries['INN'].get() or 0) if entries['INN'].get().strip() else 0,
                'Logo': entries['Logo'].get().strip(),
                'Sell_Place': entries['Sell_Place'].get().strip()
            }
            
            # Проверка рейтинга
            if data['Rating'] < 0 or data['Rating'] > 5:
                messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 5")
                return
            
            if partner:  # Обновление
                query = """UPDATE Partner SET P_Name=%s, Director_Name=%s, 
                          Contacts=%s, Rating=%s, Address=%s, INN=%s, Logo=%s, Sell_Place=%s 
                          WHERE P_ID=%s"""
                params = (data['P_Name'], data['Director_Name'], data['Contacts'], 
                         data['Rating'], data['Address'], data['INN'], data['Logo'], 
                         data['Sell_Place'], partner['P_ID'])
            else:  # Добавление
                query = """INSERT INTO Partner (P_Name, Director_Name, Contacts, 
                          Rating, Address, INN, Logo, Sell_Place) 
                          VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                params = (data['P_Name'], data['Director_Name'], data['Contacts'], 
                         data['Rating'], data['Address'], data['INN'], data['Logo'], 
                         data['Sell_Place'])
            
            if self.db.execute_update(query, params):
                messagebox.showinfo("Успех", "Данные сохранены")
                dialog.destroy()
                self.load_partners()  # Перезагружаем список
            else:
                messagebox.showerror("Ошибка", "Не удалось сохранить данные")
                
        except ValueError as e:
            messagebox.showerror("Ошибка", "Проверьте правильность числовых данных (Рейтинг, ИНН)")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")