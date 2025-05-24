import tkinter as tk
from tkinter import ttk
import math
import matplotlib.pyplot as plt
from PIL import Image, ImageTk
import re

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Multi-Function Application")
        self.geometry("800x600")
        self.configure(bg="#ffffff")
        self.return_button=None

        # Sidebar frame
        self.sidebar_width = 200
        self.sidebar_collapsed = False
        self.sidebar = tk.Frame(self, width=self.sidebar_width, bg="#d9d9d9")
        self.sidebar.pack(side="left", fill="y")

        # Main content frame
        self.main_content = tk.Frame(self, bg="#FFE5B4")
        self.main_content.pack(side="right", fill="both", expand=True)
        self.set_bg()

        #with harrington
        self.content_label=tk.Label(
            self.main_content,
            text='Welcome to the Multi-Function Calculator!',
            font=('Harrington',30),
        )
        self.content_label.place(relx=0.5,rely=0.5,anchor='center')    
        # Sidebar toggle button
        self.toggle_button = tk.Button(
            self.sidebar, text="Collapse <<", bg="#cccccc", command=self.toggle_sidebar
        )
        self.toggle_button.pack(pady=10)

        # Sidebar options
        self.add_sidebar_options()

    def set_bg(self):
        imgpath='myimg.png'
        background_image = Image.open(imgpath)
        background_image = background_image.resize((1200, 1000))
        self.bg_photo = ImageTk.PhotoImage(background_image)

        self.bg_label = tk.Label(self.main_content, image=self.bg_photo)
        self.bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

    def add_sidebar_options(self):
        #Add buttons to the sidebar for different functionalities.
        options = [
            ("Scientific Calculator", self.open_scientific_calculator),
            ("Graphing Calculator", self.open_graphing_calculator),
            ("CGPA Calculator", self.open_cgpa_calculator),
            ("BMI Calculator", self.open_bmi_calculator),
            ("Grocery List Maker", self.open_grocery_list_maker),
        ]
        for text, command in options:
            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#b3b3b3",
                font=("Arial", 12),
                relief="ridge",
            ).pack(pady=5, padx=10, fill="x")

    def toggle_sidebar(self):
    #Collapse or expand the sidebar
        if self.sidebar_collapsed:
        # Expand sidebar
          self.sidebar.pack(side='left',fill='y')
          if self.return_button:
            self.return_button.destroy()  # Destroy the return button if it exists
            self.return_button = None
          self.toggle_button.configure(text="Collapse <<")
          self.sidebar_collapsed = False
        else:
        # Collapse sidebar
            self.sidebar.pack_forget()
            self.add_return_sidebar_button()
            self.sidebar_collapsed = True

    def add_return_sidebar_button(self):
    #Add a button to return the sidebar when collapsed
     self.return_button = tk.Button(
        self.main_content,
        text="Return Sidebar >>",
        bg="#cccccc",
        command=self.toggle_sidebar,
    )
     self.return_button.pack(pady=20)


    # Functionality for Scientific Calculator
    def open_scientific_calculator(self):
        self.clear_main_content()
        self.set_bg()
        self.content_label = tk.Label(
            self.main_content,
            text="Scientific Calculator",
            font=("Vladimir Script", 30),
            bg="#FFD1DC",
        )
        self.content_label.pack(pady=20)

        self.display_var = tk.StringVar()
        display_entry = tk.Entry(
           self.main_content,
           textvariable=self.display_var,
           font=("Arial", 18),
           bd=10,
           relief='sunken',
           justify='right'
        )
        display_entry.pack(pady=10, ipadx=10, ipady=10, fill="x", padx=20)

        buttons = [
            ['7','8','9','/','√'],
            ['4','5','6','*','^'],
            ['1','2','3','-','('],
            ['0', '.', '=', '+', ')'],
            ['sin', 'cos', 'tan', 'log', 'π'],
             ['C', 'DEL', '', '', '']
        ]

        def on_button_click(value):
           current=self.display_var.get()
           entry_widget=display_entry
           if value=='C':
              self.display_var.set('')
           elif value=='DEL':
              pos=entry_widget.index(tk.INSERT)
              if pos>0:
                newtxt=current[:pos-1]+current[pos:]
                self.display_var.set(newtxt)
                entry_widget.icursor(pos-1)
           elif value=='=':
              try:
                expr = self.display_var.get()
                expr = expr.replace('×', '*')
                expr = expr.replace('÷', '/')
                expr = expr.replace('π', str(math.pi))
                expr = expr.replace('^', '**')
                expr = expr.replace('√', 'math.sqrt')
                expr = expr.replace('log', 'math.log10')
                expr = re.sub(r'sin\(([^)]+)\)', r'math.sin(math.radians(\1))', expr)
                expr = re.sub(r'cos\(([^)]+)\)', r'math.cos(math.radians(\1))', expr)
                expr = re.sub(r'tan\(([^)]+)\)', r'math.tan(math.radians(\1))', expr)
            
                result = eval(expr, {"math": math})
                self.display_var.set(str(result))
                display_entry.icursor(tk.END)
              except Exception as e:
                 self.display_var.set('Error')
                 display_entry.icursor(tk.END)

           else:
              pos=entry_widget.index(tk.INSERT)
              newtxt=current[:pos]+value+current[pos:]
              self.display_var.set(newtxt)
              entry_widget.icursor(pos+len(value)) #Move cursor fwd
              
        button_frame = tk.Frame(self.main_content, bg="#ffffff")
        button_frame.pack()

        for r,row in enumerate(buttons):
           for c,btntxt in enumerate(row):
              if btntxt:
                 tk.Button(
                    button_frame,
                    text=btntxt,
                    font=("Arial", 14),
                    width=5,
                    height=2,
                    command=lambda value=btntxt: on_button_click(value),
                    bg="#e6e6e6",
                    relief="ridge"
                ).grid(row=r, column=c, padx=5, pady=5)

    # Functionality for Graphing Calculator
    def open_graphing_calculator(self):
        self.clear_main_content()
        self.set_bg()
        self.content_label = tk.Label(
            self.main_content, text="Graphing Calculator", font=("Vladimir Script", 30), bg="#FFD1DC"
        )
        self.content_label.pack(pady=20)

        tk.Label(self.main_content, text="Enter a function of x (e.g., x**2, math.sin(x)):").pack()
        func_entry = tk.Entry(self.main_content)
        func_entry.pack()

        tk.Label(self.main_content, text="Enter starting x value:").pack()
        start_entry = tk.Entry(self.main_content)
        start_entry.pack()

        tk.Label(self.main_content, text="Enter ending x value:").pack()
        end_entry = tk.Entry(self.main_content)
        end_entry.pack()

        def plot_graph():
            try:
                func = func_entry.get()
                x_start = float(start_entry.get())
                x_end = float(end_entry.get())
                
                x_values = [x / 100.0 for x in range(int(x_start * 100), int(x_end * 100))]
                y_values = [eval(func, {"x": x, "math": math}) for x in x_values]
                
                fig, ax = plt.subplots()
                ax.plot(x_values, y_values, label=func)
                ax.set_title(f"Graph of {func}")
                ax.set_xlabel("x")
                ax.set_ylabel("y")
                ax.grid()
                ax.legend(loc='upper left')

                annotation = ax.annotate("", xy=(0, 0), xytext=(20, 20), textcoords="offset points",
                                        bbox=dict(boxstyle="round", fc="w"),
                                        arrowprops=dict(arrowstyle="->"))
                annotation.set_visible(False)

                def on_mouse_move(event):
                   if event.inaxes==ax and event.xdata is not None:
                      x=event.xdata
                      try: 
                       y=eval(func, {'x':x,'math':math})
                       annotation.xy=(x,y)
                       annotation.set_text(f'{x:.2f},{y:.2f}')
                       annotation.set_visible(True)
                       fig.canvas.draw_idle()
                      except:
                        annotation.set_visible(False)
                   else:
                      annotation.set_visible(False)
                      fig.canvas.draw_idle()
                fig.canvas.mpl_connect('motion_notify_event',on_mouse_move)
                plt.show()

            except Exception as e:
                tk.Label(self.main_content, text=f"Error: {str(e)}", fg="red").pack()

        tk.Button(self.main_content, text="Plot Graph", command=plot_graph).pack(pady=10)

    # Functionality for CGPA Calculator
    def open_cgpa_calculator(self):
        self.fields_frame=None
        self.clear_main_content()
        self.set_bg()
        self.content_label = tk.Label(
            self.main_content, text="CGPA Calculator", font=("Vladimir Script", 30), bg="#FFD1DC"
        )
        self.content_label.pack(pady=20)

        tk.Label(self.main_content, text="Enter the number of subjects:", bg="#ffffff").pack()
        num_subjects_entry = tk.Entry(self.main_content)
        num_subjects_entry.pack()

        self.cgpa_result = tk.StringVar()
        result_label = tk.Label(self.main_content, textvariable=self.cgpa_result, bg="#ffffff", font=("Arial", 14))
        result_label.pack(pady=10)

        
        def generate_fields():
            try:
                n = int(num_subjects_entry.get())

                if self.fields_frame:
                   self.fields_frame.destroy()

                self.fields_frame = tk.Frame(self.main_content, bg="#ffffff")
                self.fields_frame.pack(pady=10)
                tk.Label(self.fields_frame, text='Subject', bg='#ffffff', font=('Arial',10,'bold')).grid(row=0, column=0, padx=5, pady=5)
                tk.Label(self.fields_frame, text='Grade Points', bg='#ffffff', font=('Arial',10,'bold')).grid(row=0, column=1, padx=5, pady=5)
                tk.Label(self.fields_frame, text='Total Credits', bg='#ffffff', font=('Arial',10,'bold')).grid(row=0, column=2, padx=5, pady=5)
                
                grade_entries = []
                credit_entries = []

                for i in range(1,n+1):
                    tk.Label(self.fields_frame, text=f'Subject {i}:', bg="#ffffff").grid(row=i, column=0, padx=5, pady=5)
                    grade_entry = tk.Entry(self.fields_frame, width=10)
                    grade_entry.grid(row=i, column=1, padx=5, pady=5)
                    credit_entry = tk.Entry(self.fields_frame, width=10)
                    credit_entry.grid(row=i, column=2, padx=5, pady=5)

                    grade_entries.append(grade_entry)
                    credit_entries.append(credit_entry)

                def calculate_cgpa():
                    try:
                        total_points = 0
                        total_credits = 0
                        for grade_entry, credit_entry in zip(grade_entries, credit_entries):
                            grade_point = float(grade_entry.get())
                            credits = float(credit_entry.get())
                            total_points += grade_point * credits
                            total_credits += credits
                        cgpa = total_points / total_credits
                        self.cgpa_result.set(f"Your CGPA is: {cgpa:.2f}")
                    except ValueError:
                        self.cgpa_result.set("Invalid Input")

                tk.Button(
                    self.fields_frame,
                    text="Calculate CGPA",
                    command=calculate_cgpa,
                    bg="#b3d9ff",
                ).grid(row=n + 1, column=0, columnspan=3, pady=10)

                self.cgpa_result.set('')#Clear old

            except ValueError:
                tk.Label(self.main_content, text="Invalid Input", fg="red", bg="#ffffff").pack()

        tk.Button(self.main_content, text="Generate Fields", command=generate_fields, bg="#b3d9ff").pack(pady=10)

        result = tk.StringVar()
        tk.Label(self.main_content, textvariable=result, bg="#ffffff", font=("Arial", 14)).pack()

    # Functionality for BMI Calculator
    def open_bmi_calculator(self):
        self.clear_main_content()
        self.set_bg()
        self.content_label = tk.Label(
            self.main_content, text="BMI Calculator", font=("Vladimir Script", 30), bg="#FFD1DC"
        )
        self.content_label.pack(pady=20)
        tk.Label(self.main_content, text="Enter your weight (in kg):").pack()
        weight_entry = tk.Entry(self.main_content)
        weight_entry.pack()
        
        tk.Label(self.main_content, text="Enter your height (in meters):").pack()
        height_entry = tk.Entry(self.main_content)
        height_entry.pack()

        bmi_result=tk.StringVar()
        bmi_result_label=tk.Label(self.main_content, textvariable=bmi_result, font=('Arial',14), bg='#ffffff')
        bmi_result_label.pack(pady=10)  

        def calculate_bmi():
            try:
                weight = float(weight_entry.get())
                height = float(height_entry.get())
                bmi = weight / (height ** 2)
                category = (
                    "Underweight" if bmi < 18.5 else
                    "Normal weight" if bmi < 24.9 else
                    "Overweight" if bmi < 29.9 else
                    "Obese"
                )
                bmi_result.set(f"Your BMI is: {bmi:.2f} ({category})")
            except ValueError:
                bmi_result.set("Invalid Input", fg="red")
        tk.Button(self.main_content, text="Calculate BMI", command=calculate_bmi, bg='#b3d9ff').pack(pady=10)        

    # Functionality for Grocery List Maker
    def open_grocery_list_maker(self):
        self.clear_main_content()
        self.set_bg()
        self.content_label = tk.Label(
        self.main_content,
        text="Grocery List Maker",
        font=("Vladimir Script", 30),
        bg="#FFD1DC",
    )
        self.content_label.pack(pady=20)

        self.grocery_list = []

        def refresh_list():
           for item in tree.get_children():
              tree.delete(item)
           for i, (name, quantity) in enumerate(self.grocery_list, start=1):
             tree.insert('', 'end', values=(i, name, quantity))

        def add_item():
          name = item_entry.get().strip()
          quantity = quantity_entry.get().strip()
          if name and quantity:
            self.grocery_list.append((name, quantity))
            refresh_list()
            item_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)  # Clear the input field after adding an item

        def remove_item():
          name_remove = item_entry.get().strip()
          quantity_remove = quantity_entry.get().strip()
          
          for i, (name, quantity) in enumerate(self.grocery_list):
           if name==name_remove:
              if not quantity_remove or quantity==quantity_remove:
               del self.grocery_list[i]
               refresh_list()
               item_entry.delete(0, tk.END)
               quantity_entry.delete(0, tk.END)
               return #Remove only first matching item and exit
          self.display_message('Item not found')

        tk.Label(self.main_content, text="Enter item name:", bg="#ffffff").pack()
        item_entry = tk.Entry(self.main_content)
        item_entry.pack()

        tk.Label(self.main_content, text="Enter quantity:", bg="#ffffff").pack()
        quantity_entry = tk.Entry(self.main_content)
        quantity_entry.pack()

        buttons_frame = tk.Frame(self.main_content, bg="#ffffff")
        buttons_frame.pack(pady=10)

        tk.Button(buttons_frame, text="Add Item", command=add_item, bg="#b3d9ff").grid(
        row=0, column=0, padx=5
    )
        tk.Button(buttons_frame, text="Remove Item", command=remove_item, bg="#b3d9ff").grid(
        row=0, column=1, padx=5
    )

        columns = ("#1", "#2", "#3") 
        tree = ttk.Treeview(self.main_content, columns=columns, show="headings", height=5)
        tree.heading("#1", text="S.No")
        tree.heading("#2", text="Item Name")
        tree.heading("#3", text="Quantity")
        tree.column("#1", width=50, anchor="center")
        tree.column("#2", width=150)
        tree.column("#3", width=100, anchor="center")
        tree.pack(pady=10)

    def clear_main_content(self):
    #Clear all widgets in the main content area
        for widget in self.main_content.winfo_children():
         widget.destroy()

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()

