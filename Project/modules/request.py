# modules/requests.py
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from styles import Styles
from datetime import datetime

class RequestsModule:
    def __init__(self, parent, user_data):
        self.parent = parent
        self.user_data = user_data
        self.db = Database()
        self.current_request_id = None
        
        self.create_widgets()
        self.load_requests()
        self.load_partners()
        self.load_products()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка заявок
        self.requests_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.requests_frame, text="Список заявок")
        
        # Вкладка деталей заявок
        self.details_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.details_frame, text="Детали заявок")
        
        self.create_requests_tab()
        self.create_details_tab()
    
    def create_requests_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.requests_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Управление заявками", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Создать заявку", self.create_request).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_requests).pack(side='left', padx=5)
        
        # Таблица заявок
        table_frame = ctk.CTkFrame(self.requests_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Дата', 'Партнер', 'Скидка %', 'Сумма', 'Выполнена', 'Оплачена')
        self.requests_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        column_widths = [50, 100, 150, 80, 100, 80, 80]
        for col, width in zip(columns, column_widths):
            self.requests_tree.heading(col, text=col)
            self.requests_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.requests_tree.yview)
        self.requests_tree.configure(yscrollcommand=scrollbar.set)
        
        self.requests_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки действий
        action_frame = ctk.CTkFrame(self.requests_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkButton(action_frame, text="Просмотреть", command=self.view_request).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Редактировать", command=self.edit_request).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Удалить", command=self.delete_request).pack(side='left', padx=5)
        Styles.create_accent_button(action_frame, "Детали заявки", self.show_details).pack(side='left', padx=5)
    
    def create_details_tab(self):
        # Заголовок деталей
        details_header = ctk.CTkFrame(self.details_frame)
        details_header.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(details_header, text="Детали заявки:", 
                    font=('Segoe UI', 16, 'bold')).pack(side='left')
        
        self.current_request_label = ctk.CTkLabel(details_header, text="Не выбрано", 
                                                 font=('Segoe UI', 16))
        self.current_request_label.pack(side='left', padx=10)
        
        Styles.create_accent_button(details_header, "Добавить продукт", 
                                  self.add_request_detail).pack(side='right', padx=5)
        
        # Таблица деталей заявки
        details_table_frame = ctk.CTkFrame(self.details_frame)
        details_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Продукт', 'Количество', 'Цена', 'Сумма')
        self.details_tree = ttk.Treeview(details_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.details_tree.heading(col, text=col)
            self.details_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(details_table_frame, orient='vertical', command=self.details_tree.yview)
        self.details_tree.configure(yscrollcommand=scrollbar.set)
        
        self.details_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Итоговая информация
        summary_frame = ctk.CTkFrame(self.details_frame)
        summary_frame.pack(fill='x', padx=20, pady=10)
        
        self.total_label = ctk.CTkLabel(summary_frame, text="Общая сумма: 0 руб", 
                                       font=('Segoe UI', 14, 'bold'))
        self.total_label.pack(side='left', padx=10)
        
        self.discount_label = ctk.CTkLabel(summary_frame, text="Скидка: 0%", 
                                          font=('Segoe UI', 14))
        self.discount_label.pack(side='left', padx=10)
        
        self.final_label = ctk.CTkLabel(summary_frame, text="Итого: 0 руб", 
                                       font=('Segoe UI', 14, 'bold'))
        self.final_label.pack(side='left', padx=10)
    
    def load_requests(self):
        for item in self.requests_tree.get_children():
            self.requests_tree.delete(item)
        
        query = """SELECT r.Req_ID, r.Req_Date, p.P_Name, r.Discount, r.Total_Price, 
                          r.IsDone, r.IsPaid
                   FROM Request r 
                   JOIN Partner p ON r.P_ID = p.P_ID 
                   ORDER BY r.Req_Date DESC"""
        requests = self.db.execute_query(query)
        
        for req in requests:
            self.requests_tree.insert('', 'end', values=(
                req['Req_ID'],
                req['Req_Date'].strftime('%Y-%m-%d'),
                req['P_Name'],
                f"{req['Discount']}%",
                f"{req['Total_Price']:,} руб",
                "✅" if req['IsDone'] else "❌",
                "✅" if req['IsPaid'] else "❌"
            ))
    
    def load_partners(self):
        query = "SELECT P_ID, P_Name FROM Partner ORDER BY P_Name"
        self.partners = self.db.execute_query(query)
    
    def load_products(self):
        query = "SELECT Art_ID, P_Name, Min_Price FROM Production ORDER BY P_Name"
        self.products = self.db.execute_query(query)
    
    def show_details(self):
        selected = self.requests_tree.selection()
        if selected:
            self.notebook.select(1)  # Переключение на вкладку деталей
            request_id = self.requests_tree.item(selected[0])['values'][0]
            partner_name = self.requests_tree.item(selected[0])['values'][2]
            self.current_request_id = request_id
            self.current_request_label.configure(text=f"Заявка #{request_id} - {partner_name}")
            self.load_request_details()
        else:
            messagebox.showwarning("Внимание", "Выберите заявку для просмотра деталей")
    
    def load_request_details(self):
        if not self.current_request_id:
            return
        
        for item in self.details_tree.get_children():
            self.details_tree.delete(item)
        
        query = """SELECT rd.Req_Det_ID, p.P_Name, rd.Amount, rd.Price
                   FROM Request_Details rd 
                   JOIN Production p ON rd.Art_ID = p.Art_ID 
                   WHERE rd.Req_ID = %s"""
        details = self.db.execute_query(query, (self.current_request_id,))
        
        total_sum = 0
        for detail in details:
            detail_total = detail['Amount'] * detail['Price']
            total_sum += detail_total
            self.details_tree.insert('', 'end', values=(
                detail['Req_Det_ID'],
                detail['P_Name'],
                detail['Amount'],
                f"{detail['Price']:,} руб",
                f"{detail_total:,} руб"
            ))
        
        # Получение скидки
        discount_query = "SELECT Discount FROM Request WHERE Req_ID = %s"
        discount_result = self.db.execute_query(discount_query, (self.current_request_id,))
        discount = discount_result[0]['Discount'] if discount_result else 0
        
        final_sum = total_sum * (1 - discount / 100)
        
        self.total_label.configure(text=f"Общая сумма: {total_sum:,} руб")
        self.discount_label.configure(text=f"Скидка: {discount}%")
        self.final_label.configure(text=f"Итого: {final_sum:,.0f} руб")
    
    def create_request(self):
        self.request_dialog("Создать заявку")
    
    def add_request_detail(self):
        if not self.current_request_id:
            messagebox.showwarning("Внимание", "Сначала выберите заявку")
            return
        
        self.detail_dialog("Добавить продукт в заявку")
    
    def request_dialog(self, title, request_id=1):
        print("заявка открыта")
        dialog = ctk.CTkToplevel(self.parent)
        dialog.title(title)
        dialog.geometry("500x300")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        main_frame = ctk.CTkFrame(dialog)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text=title, font=('Segoe UI', 18, 'bold')).pack(pady=10)
        
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(fill='both', expand=True, pady=10)
        
        # Выбор партнера
        ctk.CTkLabel(form_frame, text="Партнер", font=('Segoe UI', 12)).grid(row=0, column=0, sticky='w', padx=10, pady=5)
        partner_combo = ctk.CTkComboBox(form_frame, width=300, 
                                      values=[f"{p['P_ID']} - {p['P_Name']}" for p in self.partners])
        partner_combo.grid(row=0, column=1, sticky='ew', padx=10, pady=5)
        
        # Поле скидки
        ctk.CTkLabel(form_frame, text="Скидка %", font=('Segoe UI', 12)).grid(row=1, column=0, sticky='w', padx=10, pady=5)
        discount_entry = ctk.CTkEntry(form_frame, width=300, placeholder_text="0-15")
        discount_entry.grid(row=1, column=1, sticky='ew', padx=10, pady=5)
        
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        Styles.create_accent_button(btn_frame, "Сохранить", 
                                  lambda: self.save_request(partner_combo, discount_entry, request_id, dialog)).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Отмена", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    
    def save_request(self, partner_combo, discount_entry, request_id, dialog):
        try:
            partner_id = int(partner_combo.get().split(' - ')[0])
            discount = int(discount_entry.get() or 0)
            
            if discount < 0 or discount > 15:
                messagebox.showerror("Ошибка", "Скидка должна быть от 0 до 15%")
                return
            
            if request_id:  # Обновление
                query = "UPDATE Request SET P_ID=%s, Discount=%s WHERE Req_ID=%s"
                params = (partner_id, discount, request_id)
            else:  # Добавление
                query = """INSERT INTO Request (Req_Date, P_ID, Discount, Total_Price, IsDone, IsPaid) 
                          VALUES (%s, %s, %s, %s, %s, %s)"""
                current_date = datetime.now().strftime('%Y-%m-%d')
                params = (current_date, partner_id, discount, 0, 0, 0)
            
            if self.db.execute_update(query, params):
                messagebox.showinfo("Успех", "Заявка сохранена")
                dialog.destroy()
                self.load_requests()
            else:
                messagebox.showerror("Ошибка", "Не удалось сохранить заявку")
                
        except ValueError as e:
            messagebox.showerror("Ошибка", "Проверьте правильность введенных данных")
    
    def detail_dialog(self, title):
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
        
        # Выбор продукта
        ctk.CTkLabel(form_frame, text="Продукт", font=('Segoe UI', 12)).grid(row=0, column=0, sticky='w', padx=10, pady=5)
        product_combo = ctk.CTkComboBox(form_frame, width=250, 
                                      values=[f"{p['Art_ID']} - {p['P_Name']} ({p['Min_Price']} руб)" for p in self.products])
        product_combo.grid(row=0, column=1, sticky='ew', padx=10, pady=5)
        
        # Количество
        ctk.CTkLabel(form_frame, text="Количество", font=('Segoe UI', 12)).grid(row=1, column=0, sticky='w', padx=10, pady=5)
        amount_entry = ctk.CTkEntry(form_frame, width=250)
        amount_entry.grid(row=1, column=1, sticky='ew', padx=10, pady=5)
        
        # Цена
        ctk.CTkLabel(form_frame, text="Цена", font=('Segoe UI', 12)).grid(row=2, column=0, sticky='w', padx=10, pady=5)
        price_entry = ctk.CTkEntry(form_frame, width=250)
        price_entry.grid(row=2, column=1, sticky='ew', padx=10, pady=5)
        
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        Styles.create_accent_button(btn_frame, "Добавить", 
                                  lambda: self.save_detail(product_combo, amount_entry, price_entry, dialog)).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Отмена", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    
    def save_detail(self, product_combo, amount_entry, price_entry, dialog):
        try:
            product_id = int(product_combo.get().split(' - ')[0])
            amount = int(amount_entry.get())
            price = int(price_entry.get())
            
            query = """INSERT INTO Request_Details (Art_ID, Req_ID, Amount, Price) 
                      VALUES (%s, %s, %s, %s)"""
            
            if self.db.execute_update(query, (product_id, self.current_request_id, amount, price)):
                messagebox.showinfo("Успех", "Продукт добавлен в заявку")
                dialog.destroy()
                self.load_request_details()
            else:
                messagebox.showerror("Ошибка", "Не удалось добавить продукт")
                
        except ValueError as e:
            messagebox.showerror("Ошибка", "Проверьте правильность введенных данных")
    
    def view_request(self):
        selected = self.requests_tree.selection()
        if selected:
            request_id = self.requests_tree.item(selected[0])['values'][0]
            self.show_details()
        else:
            messagebox.showwarning("Внимание", "Выберите заявку для просмотра")
    
    def edit_request(self):
        selected = self.requests_tree.selection()
        if selected:
            request_id = self.requests_tree.item(selected[0])['values'][0]
            self.request_dialog("Редактировать заявку", request_id)
        else:
            messagebox.showwarning("Внимание", "Выберите заявку для редактирования")
    
    def delete_request(self):
        selected = self.requests_tree.selection()
        if selected:
            request_id = self.requests_tree.item(selected[0])['values'][0]
            
            if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить заявку?"):
                # Сначала удаляем детали
                detail_query = "DELETE FROM Request_Details WHERE Req_ID = %s"
                self.db.execute_update(detail_query, (request_id,))
                
                # Затем саму заявку
                query = "DELETE FROM Request WHERE Req_ID = %s"
                if self.db.execute_update(query, (request_id,)):
                    messagebox.showinfo("Успех", "Заявка удалена")
                    self.load_requests()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить заявку")
        else:
            messagebox.showwarning("Внимание", "Выберите заявку для удаления")