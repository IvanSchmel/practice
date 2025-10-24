# modules/warehouse.py
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from styles import Styles
from datetime import datetime

class WarehouseModule:
    def __init__(self, parent, user_data):
        self.parent = parent
        self.user_data = user_data
        self.db = Database()
        
        self.create_widgets()
        self.load_materials()
        self.load_warehouse_docs()
        self.load_materials_history()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка материалов
        self.materials_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.materials_frame, text="Все материалы")
        
        # Вкладка движения материалов
        self.movement_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.movement_frame, text="Движение материалов")
        
        # Вкладка документов склада
        self.docs_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.docs_frame, text="Складские документы")
        
        self.create_materials_tab()
        self.create_movement_tab()
        self.create_docs_tab()
    
    def create_materials_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.materials_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Управление материалами", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Добавить материал", self.add_material).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_materials).pack(side='left', padx=5)
        
        # Таблица материалов
        table_frame = ctk.CTkFrame(self.materials_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Тип', 'Название','Кол-во в упаковке','Изображение','Ед. изм.', 'Цена')
        self.materials_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        column_widths = [50, 100, 150, 80, 80, 80, 80]
        for col, width in zip(columns, column_widths):
            self.materials_tree.heading(col, text=col)
            self.materials_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.materials_tree.yview)
        self.materials_tree.configure(yscrollcommand=scrollbar.set)
        
        self.materials_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки действий
        action_frame = ctk.CTkFrame(self.materials_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkButton(action_frame, text="Просмотреть", command=self.view_material).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Редактировать", command=self.edit_material).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Удалить", command=self.delete_material).pack(side='left', padx=5)
        #Styles.create_accent_button(action_frame, "Пополнить склад", self.add_stock).pack(side='left', padx=5)
    
    def create_movement_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.movement_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="История движения материалов", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_materials_history).pack(side='left', padx=5)
        
        # Таблица движения
        movement_table_frame = ctk.CTkFrame(self.movement_frame)
        movement_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Материал', 'Дата', 'Количество', 'Тип операции', 'Текущий остаток')
        self.movement_tree = ttk.Treeview(movement_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.movement_tree.heading(col, text=col)
            self.movement_tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(movement_table_frame, orient='vertical', command=self.movement_tree.yview)
        self.movement_tree.configure(yscrollcommand=scrollbar.set)
        
        self.movement_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def create_docs_tab(self):
        # Заголовок документов
        docs_header = ctk.CTkFrame(self.docs_frame)
        docs_header.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(docs_header, text="Складские документы", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(docs_header, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Создать документ", self.create_document).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_warehouse_docs).pack(side='left', padx=5)
        
        # Таблица документов
        docs_table_frame = ctk.CTkFrame(self.docs_frame)
        docs_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Тип', 'Дата', 'Материал', 'Количество', 'Остаток')
        self.docs_tree = ttk.Treeview(docs_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.docs_tree.heading(col, text=col)
            self.docs_tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(docs_table_frame, orient='vertical', command=self.docs_tree.yview)
        self.docs_tree.configure(yscrollcommand=scrollbar.set)
        
        self.docs_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def load_materials(self):
        for item in self.materials_tree.get_children():
            self.materials_tree.delete(item)
        
        query = """SELECT m.Material_ID, m.M_Type, m.M_Name, m.Amount_InPckg,m.Image,m.Units, m.Price, 
                          COALESCE(SUM(mh.Amount), 0) as Current_Count
                   FROM Materials m 
                   LEFT JOIN Materials_History mh ON m.Material_ID = mh.Material_ID 
                   GROUP BY m.Material_ID, m.M_Type, m.M_Name, m.Units, m.Price
                   """
        materials = self.db.execute_query(query)
        
        for material in materials:
            current_count = material['Current_Count']
            
            # Проверка на низкий запас
            if current_count <= 100:
                self.materials_tree.insert('', 'end', values=(
                    material['Material_ID'],
                    material['M_Type'],
                    material['M_Name'],
                    material['Amount_InPckg'],
                    material['Image'],
                    material['Units'],
                    f"{material['Price']:,} руб",
                    f"⚠ {current_count}" if current_count <= 100 else current_count
                ), tags=('low_stock',))
            else:
                self.materials_tree.insert('', 'end', values=(
                    material['Material_ID'],
                    material['M_Type'],
                    material['M_Name'],
                    material['Amount_InPckg'],
                    material['Image'],
                    material['Units'],
                    f"{material['Price']:,} руб",
                    current_count
                ))
        
        # Настройка тегов для цветового выделения
        self.materials_tree.tag_configure('low_stock', background='#ffcccc')
    def load_warehouse_docs(self):
        for item in self.docs_tree.get_children():
            self.docs_tree.delete(item)
        
        query = """SELECT wd.Doc_ID, wd.D_Type, wd.D_Date, m.M_Name, 
                          wd.Mat_Count, wd.Current_Count
                   FROM Warehouse_Docs wd 
                   JOIN Materials m ON wd.Material_ID = m.Material_ID 
                   ORDER BY wd.D_Date DESC"""
        docs = self.db.execute_query(query)
        
        for doc in docs:
            self.docs_tree.insert('', 'end', values=(
                doc['Doc_ID'],
                doc['D_Type'],
                doc['D_Date'].strftime('%Y-%m-%d'),
                doc['M_Name'],
                doc['Mat_Count'],
                doc['Current_Count']
            ))
    
    def load_materials_history(self):
        for item in self.movement_tree.get_children():
            self.movement_tree.delete(item)
        
        query = """SELECT mh.MatHist_ID, m.M_Name, mh.MH_Date, mh.Amount,
                          CASE WHEN mh.Amount > 0 THEN 'Поступление' ELSE 'Списание' END as OperationType,
                          (SELECT SUM(Amount) FROM Materials_History mh2 
                           WHERE mh2.Material_ID = mh.Material_ID AND mh2.MatHist_ID <= mh.MatHist_ID) as CurrentBalance
                   FROM Materials_History mh 
                   JOIN Materials m ON mh.Material_ID = m.Material_ID"""
        
        history = self.db.execute_query(query)
        
        for record in history:
            self.movement_tree.insert('', 'end', values=(
                record['MatHist_ID'],
                record['M_Name'],
                record['MH_Date'].strftime('%Y-%m-%d %H:%M'),
                record['Amount'],
                record['OperationType'],
                record['CurrentBalance'] or 0
            ))
    
    def add_material(self):
        self.material_dialog("Добавить материал")
    
    def view_material(self):
        selected = self.materials_tree.selection()
        if selected:
            material_id = self.materials_tree.item(selected[0])['values'][0]
            self.material_dialog("Просмотр материала", material_id, readonly=True)
        else:
            messagebox.showwarning("Внимание", "Выберите материал для просмотра")
    
    def edit_material(self):
        selected = self.materials_tree.selection()
        if selected:
            material_id = self.materials_tree.item(selected[0])['values'][0]
            self.material_dialog("Редактировать материал", material_id)
        else:
            messagebox.showwarning("Внимание", "Выберите материал для редактирования")
    
    def delete_material(self):
        selected = self.materials_tree.selection()
        if selected:
            material_id = self.materials_tree.item(selected[0])['values'][0]
            material_name = self.materials_tree.item(selected[0])['values'][2]
            
            if messagebox.askyesno("Подтверждение", 
                                 f"Вы уверены, что хотите удалить материал '{material_name}'?"):
                query = "DELETE FROM Materials WHERE Material_ID = %s"
                if self.db.execute_update(query, (material_id,)):
                    messagebox.showinfo("Успех", "Материал удален")
                    self.load_materials()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить материал")
        else:
            messagebox.showwarning("Внимание", "Выберите материал для удаления")
    


    def add_stock(self):
        selected = self.materials_tree.selection()
        if selected:
            material_id = self.materials_tree.item(selected[0])['values'][0]
            material_name = self.materials_tree.item(selected[0])['values'][2]
            self.stock_dialog(material_id, material_name)
        else:
            messagebox.showwarning("Внимание", "Выберите материал для пополнения")
    
    def create_document(self):
        self.document_dialog("Создать складской документ")
    
    def material_dialog(self, title, material_id=None, readonly=False):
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
            ("Тип", "M_Type", "text"),
            ("Название", "M_Name", "text"),
            ("Кол-во в упаковке", "Amount_InPckg", "number"),
            ("Ед.изм", "Units", "text"),
            ("Изображение", "Image", "text"),
            ("Цена", "Price", "number"),
            ("Мин. кол-во", "MinAllowed", "text")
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
        if material_id:
            query = "SELECT * FROM Materials WHERE Material_ID = %s"
            employee_data = self.db.execute_query(query, (material_id,))
            if employee_data:
                data = employee_data[0]
                for field, entry in entries.items():
                    if field in data and field != 'Status_ID':
                        entry.delete(0, 'end')
                        entry.insert(0, str(data[field]))
                
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        if not readonly:
            Styles.create_accent_button(btn_frame, "Сохранить", 
                                      lambda: self.save_material(entries, material_id, dialog)).pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Закрыть", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    def save_material(self,entries,material_id,dialog):
        data = {
            'M_Type' : entries["M_Type"].get(),
            'M_Name' : entries["M_Name"].get(),
            'Amount_InPckg' : entries["Amount_InPckg"].get(),
            'Units' : entries["Units"].get(),
            'Image' : entries["Image"].get(),
            'Price': entries["Price"].get(),
            'MinAllowed' : entries["MinAllowed"].get()
        }
        if material_id:
            query = """UPDATE Materials SET M_Type = %s, M_Name=%s, Amount_InPckg=%s,Units=%s,Image=%s,Price=%s,MinAllowed=%s WHERE Material_ID=%s"""
            params = (*data.values(), material_id)
        else:
            query = """Insert into  Materials (M_Type,M_Name,Amount_InPckg,Units,Image,Price,MinAllowed)
            VALUES (%s,%s,%s,%s,%s,%s,%s)"""
            params = tuple(data.values())
        if self.db.execute_update(query, params):
            messagebox.showinfo("Успех", "Данные сохранены")
            dialog.destroy()
            self.load_employees()
        else:
            messagebox.showerror("Ошибка", "Не удалось сохранить данные")
    def stock_dialog(self, material_id, material_name):
        pass
    def document_dialog(self, title):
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
            ("Тип", "D_Type", "text"),
            ("Материал", "Material_ID", "text"),
            ("Поставщик", "Importer_ID", "number"),
            ("Кол-во", "Mat_Count", "text"),
        ]
        
        entries = {}
        for i, (label, field, field_type) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label, font=('Segoe UI', 12)).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            if field_type == 'number':
                entry = ctk.CTkEntry(form_frame, width=300)
            else:
                entry = ctk.CTkEntry(form_frame, width=300)
            
            entry.grid(row=i, column=1, sticky='ew', padx=10, pady=5)
            
            entries[field] = entry
        
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)     
        Styles.create_accent_button(btn_frame, "Сохранить", 
                                  lambda: self.save_doc(entries, dialog)).pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Закрыть", command=dialog.destroy).pack(side='left', padx=5)
        
        form_frame.columnconfigure(1, weight=1)
    def save_doc(self,entries,dialog):
        data = {
            'D_Type' : entries["D_Type"].get(),
            'D_Date' : datetime.now().strftime('%Y-%m-%d'),
            'Material_ID' : entries["Material_ID"].get(),
            'Importer_ID' : entries["Importer_ID"].get(),
            'Mat_Count' : entries["Mat_Count"].get(),
            'Current_Count' : entries["Mat_Count"].get()
        }
        query = """Insert into  Warehouse_Docs (D_Type,D_Date,Material_ID,Importer_ID,Mat_Count,Current_Count)
        VALUES (%s,%s,%s,%s,%s,%s)"""
        params = (data['D_Type'],data['D_Date'],data['Material_ID'],data['Importer_ID'],data['Mat_Count'],data['Current_Count'])
        if self.db.execute_update(query, params):
            messagebox.showinfo("Успех", "Данные сохранены")
            dialog.destroy()
            self.load_employees()
        else:
            messagebox.showerror("Ошибка", "Не удалось сохранить данные")
    