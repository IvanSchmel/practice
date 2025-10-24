# modules/suppliers.py
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from styles import Styles

class SuppliersModule:
    def __init__(self, parent, user_data):
        self.parent = parent
        self.user_data = user_data
        self.db = Database()
        
        self.create_widgets()
        self.load_importers()
        self.load_importer_history()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка поставщиков
        self.importers_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.importers_frame, text="Список поставщиков")
        
        # Вкладка истории поставок
        self.history_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.history_frame, text="История поставок")
        
        self.create_importers_tab()
        self.create_history_tab()
    
    def create_importers_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.importers_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Управление поставщиками", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Добавить поставщика", self.add_importer).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_importers).pack(side='left', padx=5)
        
        # Таблица поставщиков
        table_frame = ctk.CTkFrame(self.importers_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Тип', 'Название', 'ИНН')
        self.importers_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        column_widths = [50, 100, 200, 120]
        for col, width in zip(columns, column_widths):
            self.importers_tree.heading(col, text=col)
            self.importers_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.importers_tree.yview)
        self.importers_tree.configure(yscrollcommand=scrollbar.set)
        
        self.importers_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки действий
        action_frame = ctk.CTkFrame(self.importers_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkButton(action_frame, text="Просмотреть", command=self.view_importer).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Редактировать", command=self.edit_importer).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Удалить", command=self.delete_importer).pack(side='left', padx=5)
        Styles.create_accent_button(action_frame, "История поставок", self.show_history).pack(side='left', padx=5)
    
    def create_history_tab(self):
        # Заголовок истории
        history_header = ctk.CTkFrame(self.history_frame)
        history_header.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(history_header, text="История поставок материалов", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(history_header, fg_color='transparent')
        btn_frame.pack(side='right')
        
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_importer_history).pack(side='left', padx=5)
        
        # Таблица истории
        history_table_frame = ctk.CTkFrame(self.history_frame)
        history_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Поставщик', 'Тип материала', 'Дата', 'Количество')
        self.history_tree = ttk.Treeview(history_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(history_table_frame, orient='vertical', command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def load_importers(self):
        for item in self.importers_tree.get_children():
            self.importers_tree.delete(item)
        
        query = "SELECT Importer_ID, I_Type, I_Name, INN FROM Importer ORDER BY I_Name"
        importers = self.db.execute_query(query)
        
        for importer in importers:
            self.importers_tree.insert('', 'end', values=(
                importer['Importer_ID'],
                importer['I_Type'],
                importer['I_Name'],
                importer['INN']
            ))
    
    def load_importer_history(self):
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        query = """SELECT ih.ImporterHist_ID, i.I_Name, ih.TypeOfMat, ih.I_Date, ih.Amount 
                   FROM ImporterHistory ih 
                   JOIN Importer i ON ih.ImporterID = i.Importer_ID 
                   ORDER BY ih.I_Date DESC"""
        
        history = self.db.execute_query(query)
        
        for record in history:
            self.history_tree.insert('', 'end', values=(
                record['ImporterHist_ID'],
                record['I_Name'],
                record['TypeOfMat'],
                record['I_Date'].strftime('%Y-%m-%d'),
                f"{record['Amount']:,}"
            ))
    
    def add_importer(self):
        self.importer_dialog("Добавить поставщика")
    
    def view_importer(self):
        selected = self.importers_tree.selection()
        if selected:
            importer_id = self.importers_tree.item(selected[0])['values'][0]
            self.importer_dialog("Просмотр поставщика", importer_id, readonly=True)
        else:
            messagebox.showwarning("Внимание", "Выберите поставщика для просмотра")
    
    def edit_importer(self):
        selected = self.importers_tree.selection()
        if selected:
            importer_id = self.importers_tree.item(selected[0])['values'][0]
            self.importer_dialog("Редактировать поставщика", importer_id)
        else:
            messagebox.showwarning("Внимание", "Выберите поставщика для редактирования")
    
    def delete_importer(self):
        selected = self.importers_tree.selection()
        if selected:
            importer_id = self.importers_tree.item(selected[0])['values'][0]
            importer_name = self.importers_tree.item(selected[0])['values'][2]
            
            if messagebox.askyesno("Подтверждение", 
                                 f"Вы уверены, что хотите удалить поставщика '{importer_name}'?"):
                query = "DELETE FROM Importer WHERE Importer_ID = %s"
                if self.db.execute_update(query, (importer_id,)):
                    messagebox.showinfo("Успех", "Поставщик удален")
                    self.load_importers()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить поставщика")
        else:
            messagebox.showwarning("Внимание", "Выберите поставщика для удаления")
    
    def show_history(self):
        selected = self.importers_tree.selection()
        if selected:
            self.notebook.select(1)  # Переключение на вкладку истории
            self.load_importer_history()
        else:
            messagebox.showwarning("Внимание", "Выберите поставщика для просмотра истории")
    
    def importer_dialog(self, title, importer_id=None, readonly=False):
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
        fields = [
            ("Тип", "I_Type", "text"),
            ("Название", "I_Name", "text"),
            ("ИНН", "INN", "number")
        ]
        
        entries = {}
        for i, (label, field, field_type) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label, font=('Segoe UI', 12)).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            if field_type == 'number':
                entry = ctk.CTkEntry(form_frame, width=300)
            else:
                entry = ctk.CTkEntry(form_frame, width=300)
            
            entry.grid(row=i, column=1, sticky='ew', padx=10, pady=5)
            
            if readonly:
                entry.configure(state='disabled')
            
            entries[field] = entry
        
        # Загрузка данных если редактирование
        if importer_id:
            query = "SELECT * FROM Importer WHERE Importer_ID = %s"
            employee_data = self.db.execute_query(query, (importer_id,))
            if employee_data:
                data = employee_data[0]
                for field, entry in entries.items():
                    if field in data and field:
                        entry.delete(0, 'end')
                        entry.insert(0, str(data[field]))
                
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        if not readonly:
            Styles.create_accent_button(btn_frame, "Сохранить", 
                                      lambda: self.save_importer(entries, importer_id, dialog)).pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Закрыть", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    def save_importer(self,entries,importer_id,dialog):
        data = {
            'I_Type' : entries["I_Type"].get(),
            'I_Name' : entries["I_Name"].get(),
            'INN' : entries["INN"].get(),
            
        }
        if importer_id:
            query = """UPDATE Importer SET I_Type = %s, I_Name=%s, INN=%s WHERE Importer_ID=%s"""
            params = (*data.values(), importer_id)
        else:
            query = """Insert into  Importer (I_Type,I_Name,INN)
            VALUES (%s,%s,%s)"""
            params = tuple(data.values())
        if self.db.execute_update(query, params):
            messagebox.showinfo("Успех", "Данные сохранены")
            dialog.destroy()
            self.load_employees()
        else:
            messagebox.showerror("Ошибка", "Не удалось сохранить данные")