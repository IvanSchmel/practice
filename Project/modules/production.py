# modules/products.py
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from styles import Styles

class ProductsModule:
    def __init__(self, parent,user_data):
        self.parent = parent
        self.db = Database()
        self.user_data = user_data
        self.create_widgets()
        self.load_products()
        self.load_departments()
        self.load_price_history()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка продукции
        self.products_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.products_frame, text="Продукция")
        
        # Вкладка истории цен
        self.price_history_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.price_history_frame, text="История цен")
        
        # Вкладка необходимых материалов
        self.materials_frame = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.materials_frame, text="Необходимые материалы")
        
        self.create_products_tab()
        self.create_price_history_tab()
        self.create_materials_tab()
    
    def create_products_tab(self):
        # Заголовок
        header_frame = ctk.CTkFrame(self.products_frame)
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(header_frame, text="Управление продукцией", 
                    font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        btn_frame = ctk.CTkFrame(header_frame, fg_color='transparent')
        btn_frame.pack(side='right')
        
        Styles.create_accent_button(btn_frame, "Добавить", self.add_product).pack(side='left', padx=5)
        ctk.CTkButton(btn_frame, text="Обновить", command=self.load_products).pack(side='left', padx=5)
        
        # Таблица продукции
        table_frame = ctk.CTkFrame(self.products_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('Артикул', 'Тип', 'Название', 'Мин. цена', 'Вес нетто', 'Вес брутто', 'Цех', 'Сотрудников')
        self.products_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        column_widths = [80, 100, 150, 80, 80, 80, 100, 100]
        for col, width in zip(columns, column_widths):
            self.products_tree.heading(col, text=col)
            self.products_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.products_tree.yview)
        self.products_tree.configure(yscrollcommand=scrollbar.set)
        
        self.products_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Кнопки действий
        action_frame = ctk.CTkFrame(self.products_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkButton(action_frame, text="Просмотреть", command=self.view_product).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Редактировать", command=self.edit_product).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="Удалить", command=self.delete_product).pack(side='left', padx=5)
        ctk.CTkButton(action_frame, text="История цен", command=self.show_price_history).pack(side='left', padx=5)
    
    def create_price_history_tab(self):
        # Фильтры для истории цен
        filter_frame = ctk.CTkFrame(self.price_history_frame)
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(filter_frame, text="Продукт:").pack(side='left', padx=5)
        self.price_product_combo = ctk.CTkComboBox(filter_frame, values=[])
        self.price_product_combo.pack(side='left', padx=5)
        
        Styles.create_accent_button(filter_frame, "Применить", self.load_price_history).pack(side='left', padx=10)
        
        # Таблица истории цен
        history_table_frame = ctk.CTkFrame(self.price_history_frame)
        history_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Продукт', 'Дата изменения', 'Цена')
        self.price_history_tree = ttk.Treeview(history_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.price_history_tree.heading(col, text=col)
            self.price_history_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(history_table_frame, orient='vertical', command=self.price_history_tree.yview)
        self.price_history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.price_history_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def create_materials_tab(self):
        # Фильтры для необходимых материалов
        filter_frame = ctk.CTkFrame(self.materials_frame)
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        ctk.CTkLabel(filter_frame, text="Продукт:").pack(side='left', padx=5)
        self.materials_product_combo = ctk.CTkComboBox(filter_frame, values=[])
        self.materials_product_combo.pack(side='left', padx=5)
        
        Styles.create_accent_button(filter_frame, "Применить", self.load_necessary_materials).pack(side='left', padx=10)
        Styles.create_accent_button(filter_frame, "Добавить материал", self.add_necessary_material).pack(side='left', padx=10)
        
        # Таблица необходимых материалов
        materials_table_frame = ctk.CTkFrame(self.materials_frame)
        materials_table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Материал', 'Количество', 'Единица измерения')
        self.materials_tree = ttk.Treeview(materials_table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.materials_tree.heading(col, text=col)
            self.materials_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(materials_table_frame, orient='vertical', command=self.materials_tree.yview)
        self.materials_tree.configure(yscrollcommand=scrollbar.set)
        
        self.materials_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def load_products(self):
        for item in self.products_tree.get_children():
            self.products_tree.delete(item)
        
        query = """SELECT p.Art_ID, p.P_Type, p.P_Name, p.Min_Price, p.W_Netto, p.W_Brutto, 
                          d.D_Name, p.Empl_Amount 
                   FROM Production p 
                   LEFT JOIN Department d ON p.Department_ID = d.Dep_ID 
                   ORDER BY p.P_Name"""
        products = self.db.execute_query(query)
        
        for product in products:
            self.products_tree.insert('', 'end', values=(
                product['Art_ID'],
                product['P_Type'],
                product['P_Name'],
                f"{product['Min_Price']:,}",
                product['W_Netto'],
                product['W_Brutto'],
                product['D_Name'],
                product['Empl_Amount']
            ))
        
        # Обновление комбобоксов
        product_names = [f"{p['Art_ID']} - {p['P_Name']}" for p in products]
        self.price_product_combo.configure(values=product_names)
        self.materials_product_combo.configure(values=product_names)
    
    def load_departments(self):
        query = "SELECT Dep_ID, D_Name FROM Department"
        self.departments = self.db.execute_query(query)
    
    def load_price_history(self):
        for item in self.price_history_tree.get_children():
            self.price_history_tree.delete(item)
        
        query = """SELECT mph.MPH_ID, p.P_Name, mph.MPH_Date, mph.Price 
                   FROM Min_Price_History mph 
                   JOIN Production p ON mph.Art_ID = p.Art_ID 
                   WHERE 1=1"""
        params = []
        
        product_text = self.price_product_combo.get()
        if product_text:
            product_id = product_text.split(' - ')[0]
            query += " AND mph.Art_ID = %s"
            params.append(product_id)
        
        query += " ORDER BY mph.MPH_Date DESC"
        
        price_history = self.db.execute_query(query, params)
        
        for record in price_history:
            self.price_history_tree.insert('', 'end', values=(
                record['MPH_ID'],
                record['P_Name'],
                record['MPH_Date'].strftime('%Y-%m-%d'),
                f"{record['Price']:,}"
            ))
    
    def load_necessary_materials(self):
        for item in self.materials_tree.get_children():
            self.materials_tree.delete(item)
        
        product_text = self.materials_product_combo.get()
        if not product_text:
            return
        
        product_id = product_text.split(' - ')[0]
        
        query = """SELECT nm.Nec_Mat_ID, m.M_Name, nm.Amount, m.Units 
                   FROM Necessary_Materials nm 
                   JOIN Materials m ON nm.Material_ID = m.Material_ID 
                   WHERE nm.Art_ID = %s"""
        
        materials = self.db.execute_query(query, (product_id,))
        
        for material in materials:
            self.materials_tree.insert('', 'end', values=(
                material['Nec_Mat_ID'],
                material['M_Name'],
                material['Amount'],
                material['Units']
            ))
    
    def add_product(self):
        self.product_dialog("Добавить продукт")
    
    def view_product(self):
        selected = self.products_tree.selection()
        if selected:
            product_id = self.products_tree.item(selected[0])['values'][0]
            self.product_dialog("Просмотр продукта", product_id, readonly=True)
        else:
            messagebox.showwarning("Внимание", "Выберите продукт для просмотра")
    
    def edit_product(self):
        selected = self.products_tree.selection()
        if selected:
            product_id = self.products_tree.item(selected[0])['values'][0]
            self.product_dialog("Редактировать продукт", product_id)
        else:
            messagebox.showwarning("Внимание", "Выберите продукт для редактирования")
    
    def delete_product(self):
        selected = self.products_tree.selection()
        if selected:
            product_id = self.products_tree.item(selected[0])['values'][0]
            product_name = self.products_tree.item(selected[0])['values'][2]
            
            if messagebox.askyesno("Подтверждение", 
                                 f"Вы уверены, что хотите удалить продукт '{product_name}'?"):
                query = "DELETE FROM Production WHERE Art_ID = %s"
                if self.db.execute_update(query, (product_id,)):
                    messagebox.showinfo("Успех", "Продукт удален")
                    self.load_products()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить продукт")
        else:
            messagebox.showwarning("Внимание", "Выберите продукт для удаления")
    
    def show_price_history(self):
        selected = self.products_tree.selection()
        if selected:
            self.notebook.select(1)  # Переключение на вкладку истории цен
            product_id = self.products_tree.item(selected[0])['values'][0]
            product_name = self.products_tree.item(selected[0])['values'][2]
            self.price_product_combo.set(f"{product_id} - {product_name}")
            self.load_price_history()
        else:
            messagebox.showwarning("Внимание", "Выберите продукт для просмотра истории цен")
    
    def add_necessary_material(self):
        pass
    
    def product_dialog(self, title, product_id=None, readonly=False):
        dialog = ctk.CTkToplevel(self.parent)
        dialog.title(title)
        dialog.geometry("600x800")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        main_frame = ctk.CTkFrame(dialog)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text=title, font=('Segoe UI', 18, 'bold')).pack(pady=10)
        
        # Scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(main_frame)
        scroll_frame.pack(fill='both', expand=True, pady=10)
        
        # Поля формы
        fields = [
            ("Тип продукции", "P_Type", "text"),
            ("Название", "P_Name", "text"),
            ("Описание", "Description", "text"),
            ("Изображение", "Image", "text"),
            ("Минимальная цена", "Min_Price", "number"),
            ("Вес нетто", "W_Netto", "number"),
            ("Вес брутто", "W_Brutto", "number"),
            ("Сертификат", "Certificate", "text"),
            ("Номер стандарта", "Standart_No", "text"),
            ("Время изготовления", "Made_Time", "number"),
            ("Себестоимость", "Prod_Price", "number"),
            ("Количество сотрудников", "Empl_Amount", "number")
        ]
        
        entries = {}
        
        for i, (label, field, field_type) in enumerate(fields):
            ctk.CTkLabel(scroll_frame, text=label, font=('Segoe UI', 12)).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            if field_type == 'number':
                entry = ctk.CTkEntry(scroll_frame, width=300)
            else:
                entry = ctk.CTkEntry(scroll_frame, width=300)
            
            entry.grid(row=i, column=1, sticky='ew', padx=10, pady=5)
            
            if readonly:
                entry.configure(state='disabled')
            
            entries[field] = entry
        
        # ComboBox для цеха
        ctk.CTkLabel(scroll_frame, text="Цех", font=('Segoe UI', 12)).grid(row=len(fields), column=0, sticky='w', padx=10, pady=5)
        department_combo = ctk.CTkComboBox(scroll_frame, width=300, values=[d['D_Name'] for d in self.departments])
        department_combo.grid(row=len(fields), column=1, sticky='ew', padx=10, pady=5)
        
        if readonly:
            department_combo.configure(state='disabled')
        
        entries['Department_ID'] = department_combo
        
        # Загрузка данных если редактирование
        if product_id:
            query = "SELECT * FROM Production WHERE Art_ID = %s"
            product_data = self.db.execute_query(query, (product_id,))
            if product_data:
                data = product_data[0]
                for field, entry in entries.items():
                    if field in data and field != 'Department_ID':
                        entry.delete(0, 'end')
                        entry.insert(0, str(data[field]))
                
                # Установка цеха
                if data['Department_ID']:
                    dept_query = "SELECT D_Name FROM Department WHERE Dep_ID = %s"
                    dept_data = self.db.execute_query(dept_query, (data['Department_ID'],))
                    if dept_data:
                        department_combo.set(dept_data[0]['D_Name'])
        
        # Кнопки
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=10)
        
        if not readonly:
            Styles.create_accent_button(btn_frame, "Сохранить", 
                                      lambda: self.save_product(entries, product_id, dialog)).pack(side='left', padx=5)
        
        ctk.CTkButton(btn_frame, text="Закрыть", command=dialog.destroy).pack(side='left', padx=5)
        
        scroll_frame.columnconfigure(1, weight=1)
    
    def save_product(self, entries, product_id, dialog):
        try:
            # Получение Department_ID из названия цеха
            dept_name = entries['Department_ID'].get()
            dept_id = None
            for d in self.departments:
                if d['D_Name'] == dept_name:
                    dept_id = d['Dep_ID']
                    break
            
            if not dept_id:
                messagebox.showerror("Ошибка", "Укажите корректный цех")
                return
            
            data = {
                'P_Type': entries['P_Type'].get(),
                'P_Name': entries['P_Name'].get(),
                'Description': entries['Description'].get(),
                'Image': entries['Image'].get(),
                'Min_Price': int(entries['Min_Price'].get()),
                'W_Netto': int(entries['W_Netto'].get()),
                'W_Brutto': int(entries['W_Brutto'].get()),
                'Certificate': entries['Certificate'].get(),
                'Standart_No': entries['Standart_No'].get(),
                'Made_Time': int(entries['Made_Time'].get()),
                'Prod_Price': int(entries['Prod_Price'].get()),
                'Empl_Amount': int(entries['Empl_Amount'].get()),
                'Department_ID': dept_id
            }
            
            if product_id:  # Обновление
                query = """UPDATE Production SET P_Type=%s, P_Name=%s, Description=%s, Image=%s, 
                          Min_Price=%s, W_Netto=%s, W_Brutto=%s, Certificate=%s, Standart_No=%s, 
                          Made_Time=%s, Prod_Price=%s, Empl_Amount=%s, Department_ID=%s 
                          WHERE Art_ID=%s"""
                params = (*data.values(), product_id)
            else:  # Добавление
                query = """INSERT INTO Production (P_Type, P_Name, Description, Image, Min_Price, 
                          W_Netto, W_Brutto, Certificate, Standart_No, Made_Time, Prod_Price, 
                          Empl_Amount, Department_ID) 
                          VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
                params = tuple(data.values())
            
            if self.db.execute_update(query, params):
                messagebox.showinfo("Успех", "Данные сохранены")
                dialog.destroy()
                self.load_products()
            else:
                messagebox.showerror("Ошибка", "Не удалось сохранить данные")
                
        except ValueError as e:
            messagebox.showerror("Ошибка", "Проверьте правильность введенных данных")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")