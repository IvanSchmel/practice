# modules/employees.py
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from styles import Styles

class EmployeesModule:
    def __init__(self, parent,user_data):
        self.parent = parent
        self.db = Database()
        self.user_data = user_data
        self.create_widgets()
        self.load_employees()
        self.load_work_statuses()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка сотрудников
        self.employees_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.employees_frame, text="Сотрудники")
        
        # Вкладка доступа
        self.access_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.access_frame, text="Контроль доступа")
        
        self.create_employees_tab()
        self.create_access_tab()
    
    def create_employees_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.employees_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Управление сотрудниками", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Добавить", self.add_employee).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_employees).pack(side='left', padx=5)
        
        # Таблица сотрудников
        table_frame = ctk.CTkFrame(self.employees_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'ФИО', 'Дата рождения', 'Паспорт', 'Банковский счет', 'Семья', 'Здоровье', 'Должность')
        self.employees_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        column_widths = [50, 150, 100, 120, 120, 100, 100, 120]
        for col, width in zip(columns, column_widths):
            self.employees_tree.heading(col, text=col)
            self.employees_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.employees_tree.yview)
        self.employees_tree.configure(yscrollcommand=scrollbar.set)
        
        self.employees_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки действий
        action_frame = ctk.CTkFrame(self.employees_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkButton(action_frame, text="Просмотреть", command=self.view_employee).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Редактировать", command=self.edit_employee).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Удалить", command=self.delete_employee).pack(side='left', padx=5)
    
    def create_access_tab(self):
        # Фильтры для доступа
        filter_frame = ctk.CTkFrame(self.access_frame)
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(filter_frame, text="Сотрудник:").pack(side='left', padx=5)
        self.access_employee_combo = ctk.CTkComboBox(filter_frame, values=[])
        self.access_employee_combo.pack(side='left', padx=5)
        
        ctk.CTkLabel(filter_frame, text="Дата с:").pack(side='left', padx=5)
        self.access_date_from = ctk.CTkEntry(filter_frame, width=100, placeholder_text="ГГГГ-ММ-ДД")
        self.access_date_from.pack(side='left', padx=5)
        
        ctk.CTkLabel(filter_frame, text="по:").pack(side='left', padx=5)
        self.access_date_to = ctk.CTkEntry(filter_frame, width=100, placeholder_text="ГГГГ-ММ-ДД")
        self.access_date_to.pack(side='left', padx=5)
        
        Styles.create_accent_button(filter_frame, "Применить", self.load_access_logs).pack(side='left', padx=10)
        
        # Таблица доступа
        access_table_frame = ctk.CTkFrame(self.access_frame)
        access_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Сотрудник', 'Дата и время', 'Зона')
        self.access_tree = ttk.Treeview(access_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.access_tree.heading(col, text=col)
            self.access_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(access_table_frame, orient='vertical', command=self.access_tree.yview)
        self.access_tree.configure(yscrollcommand=scrollbar.set)
        
        self.access_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def load_employees(self):
        for item in self.employees_tree.get_children():
            self.employees_tree.delete(item)
        
        query = """SELECT e.E_ID, e.E_Name, e.DOB, e.Passport, e.Bank_Account, 
                          e.Family, e.Health, ws.Work_Name 
                   FROM Employees e 
                   LEFT JOIN WorkStatus ws ON e.Status_ID = ws.Status_ID 
                   ORDER BY e.E_Name"""
        employees = self.db.execute_query(query)
        
        for emp in employees:
            self.employees_tree.insert('', 'end', values=(
                emp['E_ID'],
                emp['E_Name'],
                emp['DOB'].strftime('%Y-%m-%d') if emp['DOB'] else '',
                emp['Passport'],
                emp['Bank_Account'],
                emp['Family'],
                emp['Health'],
                emp['Work_Name']
            ))
        
        # Обновление комбобокса для доступа
        employee_names = [f"{e['E_ID']} - {e['E_Name']}" for e in employees]
        self.access_employee_combo.configure(values=employee_names)
    
    def load_work_statuses(self):
        query = "SELECT Status_ID, Work_Name FROM WorkStatus"
        self.work_statuses = self.db.execute_query(query)
    
    def load_access_logs(self):
        for item in self.access_tree.get_children():
            self.access_tree.delete(item)
        
        query = """SELECT da.Access_ID, e.E_Name, da.EnterTime, da.Area 
                   FROM Door_Access da 
                   JOIN Employees e ON da.E_ID = e.E_ID 
                   WHERE 1=1"""
        params = []
        
        employee_text = self.access_employee_combo.get()
        if employee_text:
            employee_id = employee_text.split(' - ')[0]
            query += " AND da.E_ID = %s"
            params.append(employee_id)
        
        date_from = self.access_date_from.get()
        if date_from:
            query += " AND da.EnterTime >= %s"
            params.append(date_from)
        
        date_to = self.access_date_to.get()
        if date_to:
            query += " AND da.EnterTime <= %s"
            params.append(date_to)
        
        
        access_logs = self.db.execute_query(query, params)
        
        for log in access_logs:
            self.access_tree.insert('', 'end', values=(
                log['Access_ID'],
                log['E_Name'],
                log['ETime'].strftime('%Y-%m-%d %H:%M:%S'),
                log['Area']
            ))
    
    def add_employee(self):
        self.employee_dialog("Добавить сотрудника")
    
    def view_employee(self):
        selected = self.employees_tree.selection()
        if selected:
            employee_id = self.employees_tree.item(selected[0])['values'][0]
            self.employee_dialog("Просмотр сотрудника", employee_id, readonly=True)
        else:
            messagebox.showwarning("Внимание", "Выберите сотрудника для просмотра")
    
    def edit_employee(self):
        selected = self.employees_tree.selection()
        if selected:
            employee_id = self.employees_tree.item(selected[0])['values'][0]
            self.employee_dialog("Редактировать сотрудника", employee_id)
        else:
            messagebox.showwarning("Внимание", "Выберите сотрудника для редактирования")
    
    def delete_employee(self):
        selected = self.employees_tree.selection()
        if selected:
            employee_id = self.employees_tree.item(selected[0])['values'][0]
            employee_name = self.employees_tree.item(selected[0])['values'][1]
            
            if messagebox.askyesno("Подтверждение", 
                                 f"Вы уверены, что хотите удалить сотрудника '{employee_name}'?"):
                query = "DELETE FROM Employees WHERE E_ID = %s"
                if self.db.execute_update(query, (employee_id,)):
                    messagebox.showinfo("Успех", "Сотрудник удален")
                    self.load_employees()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить сотрудника")
        else:
            messagebox.showwarning("Внимание", "Выберите сотрудника для удаления")
    
    def employee_dialog(self, title, employee_id=None, readonly=False):
        dialog = ctk.CTkToplevel(self.parent)
        dialog.title(title)
        dialog.geometry("500x600")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        main_frame = ctk.CTkFrame(dialog)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text=title, font=('Segoe UI', 18, 'bold')).pack(pady=10)
        
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(fill='both', expand=True, pady=10)
        
        # Поля формы
        fields = [
            ("ФИО", "E_Name", "text"),
            ("Дата рождения", "DOB", "date"),
            ("Паспорт", "Passport", "number"),
            ("Банковский счет", "Bank_Account", "text"),
            ("Семейное положение", "Family", "text"),
            ("Состояние здоровья", "Health", "text")
        ]
        
        entries = {}
        
        for i, (label, field, field_type) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label, font=('Segoe UI', 12)).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            if field_type == 'number':
                entry = ctk.CTkEntry(form_frame, width=300)
            elif field_type == 'date':
                entry = ctk.CTkEntry(form_frame, width=300, placeholder_text="ГГГГ-ММ-ДД")
            else:
                entry = ctk.CTkEntry(form_frame, width=300)
            
            entry.grid(row=i, column=1, sticky='ew', padx=10, pady=5)
            
            if readonly:
                entry.configure(state='disabled')
            
            entries[field] = entry
        
        # ComboBox для должности
        ctk.CTkLabel(form_frame, text="Должность", font=('Segoe UI', 12)).grid(row=len(fields), column=0, sticky='w', padx=10, pady=5)
        status_combo = ctk.CTkComboBox(form_frame, width=300, values=[ws['Work_Name'] for ws in self.work_statuses])
        status_combo.grid(row=len(fields), column=1, sticky='ew', padx=10, pady=5)
        
        if readonly:
            status_combo.configure(state='disabled')
        
        entries['Status_ID'] = status_combo
        
        # Загрузка данных если редактирование
        if employee_id:
            query = "SELECT * FROM Employees WHERE E_ID = %s"
            employee_data = self.db.execute_query(query, (employee_id,))
            if employee_data:
                data = employee_data[0]
                for field, entry in entries.items():
                    if field in data and field != 'Status_ID':
                        entry.delete(0, 'end')
                        entry.insert(0, str(data[field]))
                
                # Установка должности
                if data['Status_ID']:
                    status_query = "SELECT Work_Name FROM WorkStatus WHERE Status_ID = %s"
                    status_data = self.db.execute_query(status_query, (data['Status_ID'],))
                    if status_data:
                        status_combo.set(status_data[0]['Work_Name'])
        
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        if not readonly:
            Styles.create_accent_button(btn_frame, "Сохранить", 
                                      lambda: self.save_employee(entries, employee_id, dialog)).pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Закрыть", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    
    def save_employee(self, entries, employee_id, dialog):
        try:
            status_name = entries['Status_ID'].get()
            status_id = None
            for ws in self.work_statuses:
                if ws['Work_Name'] == status_name:
                    status_id = ws['Status_ID']
                    break
            
            if not status_id:
                messagebox.showerror("Ошибка", "Укажите корректную должность")
                return
            
            data = {
                'E_Name': entries['E_Name'].get(),
                'DOB': entries['DOB'].get(),
                'Passport': int(entries['Passport'].get()),
                'Bank_Account': entries['Bank_Account'].get(),
                'Family': entries['Family'].get(),
                'Health': entries['Health'].get(),
                'Status_ID': status_id
            }
            
            if employee_id:  # Обновление
                query = """UPDATE Employees SET E_Name=%s, DOB=%s, Passport=%s, Bank_Account=%s, 
                          Family=%s, Health=%s, Status_ID=%s WHERE E_ID=%s"""
                params = (*data.values(), employee_id)
            else:  # Добавление
                query = """INSERT INTO Employees (E_Name, DOB, Passport, Bank_Account, Family, Health, Status_ID) 
                          VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                params = tuple(data.values())
            
            if self.db.execute_update(query, params):
                messagebox.showinfo("Успех", "Данные сохранены")
                dialog.destroy()
                self.load_employees()
            else:
                messagebox.showerror("Ошибка", "Не удалось сохранить данные")
                
        except ValueError as e:
            messagebox.showerror("Ошибка", "Проверьте правильность введенных данных")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")