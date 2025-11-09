"""
app.py - Professional Mood Journal Application
Enhanced Version with Rich Report Formatting & Professional Design
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from datetime import datetime, timedelta 

try:
    import pandas as pd
except ImportError:
    pd = None

from database import Database
from journal_entry import JournalEntry
from mood_analyzer import MoodAnalyzer
from report_generator import ReportGenerator
from recommend import User

class JournalApp:
    """Main application class for the Mood Journal."""
    
    # 🎨 Professional Color Scheme
    COLORS = {
        'primary': '#2c5aa0',
        'primary_dark': '#1e3d6f',
        'primary_light': '#e7f3ff',
        'success': '#28a745',
        'success_dark': '#218838',
        'danger': '#dc3545',
        'danger_dark': '#c82333',
        'warning': '#ffc107',
        'info': '#17a2b8',
        'info_dark': '#138496',
        'secondary': '#6c757d',
        'secondary_dark': '#5a6268',
        'light_bg': '#f8f9fa',
        'card_bg': '#ffffff',
        'text_dark': '#212529',
        'text_muted': '#6c757d',
        'border': '#d0d0d0'
    }
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sentiment Scripter")
        
        # Full screen setup
        self.root.state('zoomed')
        self.root.resizable(True, True)
        
        # Initialize components
        self.db = Database()
        self.analyzer = MoodAnalyzer()
        self.report_gen = ReportGenerator()
        self.current_user = None
        
        # Configure professional style
        self.configure_styles()
        
        # Show login screen
        self.show_login()
    
    def configure_styles(self):
        """Configure all ttk styles in one place."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Treeview Heading Style
        self.style.configure("Treeview.Heading", 
                            font=('Arial', 12, 'bold'),
                            background=self.COLORS['primary'], 
                            foreground="white", 
                            relief="flat")
        
        # Treeview Row Style
        self.style.configure("Treeview", 
                            font=('Arial', 11),
                            rowheight=28,
                            fieldbackground=self.COLORS['card_bg'],
                            foreground=self.COLORS['text_dark'])
        
        # Selection Style
        self.style.map('Treeview', 
                       background=[('selected', self.COLORS['primary_light']), 
                                 ('!focus', self.COLORS['card_bg'])], 
                       foreground=[('selected', self.COLORS['primary'])], 
                       fieldbackground=[('selected', self.COLORS['card_bg'])]) 
        
        self.style.map('Treeview.Heading',
                       background=[('active', self.COLORS['primary'])],
                       foreground=[('active', 'white')])
        
        # Notebook Style
        self.style.configure('Professional.TNotebook', 
                           background=self.COLORS['light_bg'], 
                           borderwidth=0)
        self.style.configure('Professional.TNotebook.Tab', 
                           background='#dee2e6', 
                           foreground='#495057',
                           padding=[25, 12],
                           font=('Arial', 11, 'bold'))
        self.style.map('Professional.TNotebook.Tab',
                     background=[('selected', self.COLORS['primary'])],
                     foreground=[('selected', 'white')])
    
    def create_button(self, parent, text, command, bg_color, width=None):
        """Helper method to create consistent professional buttons."""
        btn = tk.Button(parent, text=text, command=command,
                       font=('Arial', 11, 'bold'), 
                       bg=bg_color, 
                       fg='white',
                       bd=0, 
                       relief=tk.RAISED, 
                       cursor='hand2',
                       padx=20, 
                       pady=10)
        
        if width:
            btn.config(width=width)
        
        # Add hover effect
        darker_color = self.get_darker_color(bg_color)
        
        def on_enter(e):
            btn['bg'] = darker_color
            btn['relief'] = tk.SUNKEN
        
        def on_leave(e):
            btn['bg'] = bg_color
            btn['relief'] = tk.RAISED
        
        btn.bind('<Enter>', on_enter)
        btn.bind('<Leave>', on_leave)
        
        return btn
    
    def get_darker_color(self, color):
        """Get a darker shade of the given color."""
        color_map = {
            self.COLORS['primary']: self.COLORS['primary_dark'],
            self.COLORS['success']: self.COLORS['success_dark'],
            self.COLORS['danger']: self.COLORS['danger_dark'],
            self.COLORS['info']: self.COLORS['info_dark'],
            self.COLORS['secondary']: self.COLORS['secondary_dark']
        }
        return color_map.get(color, color)
    
    def show_login(self):
        """Display professional login screen."""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.configure(bg='#4a7ba7')
        
        main_frame = tk.Frame(self.root, bg='#4a7ba7')
        main_frame.pack(fill='both', expand=True)
        
        login_frame = tk.Frame(main_frame, bg='#f5f5f5', relief=tk.RAISED, bd=2)
        login_frame.place(relx=0.5, rely=0.5, anchor='center', width=450, height=550)
        
        card = tk.Frame(login_frame, bg=self.COLORS['card_bg'], relief=tk.FLAT, bd=0)
        card.pack(fill='both', expand=True, padx=2, pady=2)
        
        tk.Label(card, text="🔐 SIGN IN", font=('Arial', 24, 'bold'),
                bg=self.COLORS['card_bg'], fg=self.COLORS['primary']).pack(pady=(40, 10))
        
        tk.Label(card, text="Welcome back! Please login to your account",
                font=('Arial', 10), bg=self.COLORS['card_bg'], 
                fg=self.COLORS['text_muted']).pack(pady=(0, 30))
        
        # Username field
        self.create_login_field(card, "Username", False)
        
        # Password field
        self.create_login_field(card, "Password", True)
        
        # Bind Enter key
        self.username_entry.bind('<Return>', lambda e: self.password_entry.focus())
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Buttons
        btn_frame = tk.Frame(card, bg=self.COLORS['card_bg'])
        btn_frame.pack(pady=(35, 20), padx=50, fill='x')
        
        login_btn = self.create_button(btn_frame, "🚀 SIGN IN", self.login, 
                                       self.COLORS['primary'])
        login_btn.pack(fill='x', pady=8, ipady=10)
        
        tk.Label(card, text="─ OR ─", font=('Arial', 9), 
                bg=self.COLORS['card_bg'], fg='#888888').pack(pady=15)
        
        register_btn = tk.Button(btn_frame, text="📝 CREATE ACCOUNT", 
                                command=self.register,
                                font=('Arial', 11, 'bold'), 
                                bg='#f8f9fa', 
                                fg=self.COLORS['primary'],
                                bd=1, relief=tk.GROOVE, cursor='hand2', 
                                activebackground='#e9ecef',
                                padx=20, pady=8)
        register_btn.pack(fill='x', pady=5, ipady=8)
        
        tk.Label(card, text="© 2024 Mood Journal App", font=('Arial', 8),
                bg=self.COLORS['card_bg'], fg='#999999').pack(side=tk.BOTTOM, pady=15)
        
        self.username_entry.focus()
    
    def create_login_field(self, parent, label_text, is_password):
        """Helper to create login input fields."""
        tk.Label(parent, text=label_text, font=('Arial', 10, 'bold'),
                bg=self.COLORS['card_bg'], fg='#333333', 
                anchor='w').pack(pady=(15, 5), padx=50, fill='x')
        
        field_frame = tk.Frame(parent, bg=self.COLORS['card_bg'], 
                              relief=tk.FLAT, highlightthickness=2, 
                              highlightbackground=self.COLORS['border'], 
                              highlightcolor=self.COLORS['primary'])
        field_frame.pack(pady=5, padx=50, fill='x')
        
        if is_password:
            self.password_entry = tk.Entry(field_frame, font=('Arial', 11), 
                                          bg=self.COLORS['card_bg'], 
                                          fg='#333333', bd=0, relief=tk.FLAT, 
                                          show='●', 
                                          insertbackground=self.COLORS['primary'], 
                                          width=30)
            self.password_entry.pack(pady=12, padx=15, fill='x')
        else:
            self.username_entry = tk.Entry(field_frame, font=('Arial', 11), 
                                          bg=self.COLORS['card_bg'], 
                                          fg='#333333', bd=0, relief=tk.FLAT,
                                          insertbackground=self.COLORS['primary'], 
                                          width=30)
            self.username_entry.pack(pady=12, padx=15, fill='x')
    
    def login(self):
        """Handle user login."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "❌ Please enter both username and password")
            return
        
        user_id = self.db.verify_user(username, password)
        if user_id:
            self.current_user = User(user_id, username)
            self.load_user_entries()
            self.show_main_app()
        else:
            messagebox.showerror("Login Failed", "❌ Invalid username or password")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def register(self):
        """Handle user registration."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "❌ Please enter both username and password")
            return
        
        if len(password) < 6:
            messagebox.showerror("Error", "❌ Password must be at least 6 characters long")
            return
        
        if self.db.get_user(username):
            messagebox.showerror("Error", "❌ Username already exists. Please choose another.")
            return
        
        user_id = self.db.create_user(username, password)
        self.current_user = User(user_id, username)
        messagebox.showinfo("Success", f"✅ Account created successfully!\nWelcome, {username}!")
        self.show_main_app()
    
    def load_user_entries(self):
        """Load all entries for current user."""
        entries = self.db.get_entries(self.current_user.user_id)
        self.current_user.entries = entries
    
    def show_main_app(self):
        """Display main application interface."""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.configure(bg=self.COLORS['light_bg'])
        
        # Professional header
        self.create_header()
        
        # Main content
        content_frame = tk.Frame(self.root, bg=self.COLORS['light_bg'])
        content_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.notebook = ttk.Notebook(content_frame, style='Professional.TNotebook')
        self.notebook.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Create tabs
        self.create_write_tab()
        self.create_entries_tab()
        self.create_analytics_tab()
    
    def create_header(self):
        """Create professional header bar."""
        top_bar = tk.Frame(self.root, bg=self.COLORS['primary'], height=80)
        top_bar.pack(fill=tk.X, side=tk.TOP)
        top_bar.pack_propagate(False)
        
        # Left - Logo & User info
        left_frame = tk.Frame(top_bar, bg=self.COLORS['primary'])
        left_frame.pack(side=tk.LEFT, padx=25, pady=20)
        
        logo_frame = tk.Frame(left_frame, bg=self.COLORS['primary_dark'], 
                             width=45, height=45, relief=tk.RAISED, bd=1)
        logo_frame.pack(side=tk.LEFT, padx=(0, 15))
        logo_frame.pack_propagate(False)
        
        tk.Label(logo_frame, text="📔", font=('Arial', 18),
                bg=self.COLORS['primary_dark'], fg='white').pack(expand=True)
        
        user_info = tk.Frame(left_frame, bg=self.COLORS['primary'])
        user_info.pack(side=tk.LEFT)
        
        tk.Label(user_info, text=f"👤 {self.current_user.username}",
                font=('Arial', 14, 'bold'), bg=self.COLORS['primary'], 
                fg='white').pack(anchor='w')
        tk.Label(user_info, text="🟢 Active User",
                font=('Arial', 9), bg=self.COLORS['primary'], 
                fg='#c9d6f0').pack(anchor='w')
        
        # Right - Logout button
        right_frame = tk.Frame(top_bar, bg=self.COLORS['primary'])
        right_frame.pack(side=tk.RIGHT, padx=25, pady=20)
        
        logout_btn = self.create_button(right_frame, "🚪 LOGOUT", self.logout, 
                                        self.COLORS['danger'])
        logout_btn.pack()
        
        # Center - App title
        title_frame = tk.Frame(top_bar, bg=self.COLORS['primary'])
        title_frame.pack(expand=True, pady=20)
        
        tk.Label(title_frame, text="📔 SENTIMENT SCRIPTER", font=('Arial', 22, 'bold'),
                bg=self.COLORS['primary'], fg='white').pack()
    
    def create_write_tab(self):
        """Create write entry tab."""
        write_frame = tk.Frame(self.notebook, bg=self.COLORS['light_bg'])
        self.notebook.add(write_frame, text="✏️ WRITE ENTRIES")
        
        main_container = tk.Frame(write_frame, bg=self.COLORS['light_bg'])
        main_container.pack(fill='both', expand=True, padx=50, pady=30)
        
        # Title
        tk.Label(main_container, text="✏️ WRITE ENTRIES", 
                font=('Arial', 24, 'bold'), bg=self.COLORS['light_bg'], 
                fg=self.COLORS['primary']).pack(pady=(0, 10))
        
        tk.Label(main_container, text="✨ Express your thoughts and feelings freely - Your journal is your safe space", 
                font=('Arial', 12), bg=self.COLORS['light_bg'], 
                fg=self.COLORS['text_muted']).pack(pady=(0, 25))
        
        # Button container
        btn_container = tk.Frame(main_container, bg=self.COLORS['light_bg'])
        btn_container.pack(side=tk.BOTTOM, pady=25) 
        
        save_btn = self.create_button(btn_container, "💾 SAVE ENTRY", 
                                      self.save_entry, self.COLORS['success'])
        save_btn.pack(side=tk.LEFT, padx=15)
        
        clear_btn = self.create_button(btn_container, "🗑️ CLEAR", 
                                       self.clear_entry, self.COLORS['secondary'])
        clear_btn.pack(side=tk.LEFT, padx=15)
        
        # Text area with professional border
        text_outer = tk.Frame(main_container, bg=self.COLORS['primary'], 
                             relief=tk.RAISED, bd=2)
        text_outer.pack(fill='both', expand=True)
        
        text_container = tk.Frame(text_outer, bg=self.COLORS['card_bg'], relief=tk.FLAT)
        text_container.pack(fill='both', expand=True, padx=3, pady=3)
        
        self.entry_text = scrolledtext.ScrolledText(text_container, font=('Arial', 12),
                                                    wrap=tk.WORD, bg=self.COLORS['card_bg'],
                                                    fg=self.COLORS['text_dark'], bd=0, 
                                                    relief=tk.FLAT,
                                                    insertbackground=self.COLORS['primary'],
                                                    padx=20, pady=20, 
                                                    selectbackground=self.COLORS['primary_light'])
        self.entry_text.pack(fill='both', expand=True)
    
    def create_entries_tab(self):
        """Create entries list tab using Treeview."""
        entries_frame = tk.Frame(self.notebook, bg=self.COLORS['light_bg'])
        self.notebook.add(entries_frame, text="📚 ENTRIES LIST")
        
        # Header Frame
        header = tk.Frame(entries_frame, bg=self.COLORS['light_bg'])
        header.pack(fill='x', padx=50, pady=20)
        
        tk.Label(header, text="📚 ENTRIES LIST", font=('Arial', 24, 'bold'),
                bg=self.COLORS['light_bg'], fg=self.COLORS['primary']).pack(side='left')
        
        # Action buttons container
        btn_container = tk.Frame(header, bg=self.COLORS['light_bg'])
        btn_container.pack(side='right')
        
        refresh_btn = self.create_button(btn_container, "🔄 REFRESH", 
                                         self.refresh_entries, self.COLORS['info'])
        refresh_btn.pack(side='left', padx=5)
        
        delete_btn = self.create_button(btn_container, "🗑️ DELETE", 
                                        self.delete_selected_entry, self.COLORS['danger'])
        delete_btn.pack(side='left', padx=5)
        
        export_btn = self.create_button(btn_container, "📤 EXPORT", 
                                        self.export_entries, self.COLORS['success'])
        export_btn.pack(side='left', padx=5)
        
        # Search/Filter Frame
        filter_frame = tk.Frame(entries_frame, bg=self.COLORS['light_bg'], 
                               bd=1, relief=tk.SOLID)
        filter_frame.pack(fill='x', padx=50, pady=(0, 15))
        
        tk.Label(filter_frame, text="📅 Date (YYYY-MM-DD):", font=('Arial', 10, 'bold'),
                 bg=self.COLORS['light_bg'], fg='#495057').pack(side='left', 
                                                                 padx=(15, 5), pady=10)
        self.date_filter_entry = tk.Entry(filter_frame, font=('Arial', 10), width=15)
        self.date_filter_entry.pack(side='left', padx=(0, 20), ipady=2)
        
        tk.Label(filter_frame, text="😊 Mood:", font=('Arial', 10, 'bold'),
                 bg=self.COLORS['light_bg'], fg='#495057').pack(side='left', 
                                                                 padx=(10, 5), pady=10)
        
        mood_options = ["", "Positive", "Neutral", "Negative"] 
        self.mood_filter_var = tk.StringVar(value=mood_options[0])
        self.mood_filter_combo = ttk.Combobox(filter_frame, 
                                             textvariable=self.mood_filter_var,
                                             values=mood_options, 
                                             state='readonly',
                                             font=('Arial', 10),
                                             width=12)
        self.mood_filter_combo.pack(side='left', padx=(0, 20), ipady=2)
        
        search_btn = self.create_button(filter_frame, "🔍 SEARCH", 
                                        self.apply_filters, self.COLORS['primary'])
        search_btn.pack(side='left', padx=10)
        
        clear_filter_btn = self.create_button(filter_frame, "✖️ CLEAR FILTER", 
                                              self.clear_filters, self.COLORS['secondary'])
        clear_filter_btn.pack(side='left', padx=10)
        
        # Entries list with professional border
        list_outer = tk.Frame(entries_frame, bg=self.COLORS['primary'], 
                             relief=tk.RAISED, bd=2)
        list_outer.pack(fill='both', expand=True, padx=50, pady=(0, 30))
        
        list_container = tk.Frame(list_outer, bg=self.COLORS['card_bg'], relief=tk.FLAT)
        list_container.pack(fill='both', expand=True, padx=3, pady=3)
        
        # Treeview setup
        columns = ('Date & Time', 'Entry Content', 'Mood') 
        self.entries_tree = ttk.Treeview(list_container, columns=columns, 
                                        show='headings', style="Treeview")
        
        self.entries_tree.heading('Date & Time', text='📅 Date & Time', anchor=tk.W)
        self.entries_tree.heading('Entry Content', text='📖 Entry Content', anchor=tk.W)
        self.entries_tree.heading('Mood', text='😊 Mood', anchor=tk.CENTER)
        
        self.entries_tree.column('Date & Time', width=180, stretch=tk.NO, anchor=tk.W)
        self.entries_tree.column('Entry Content', stretch=tk.YES, anchor=tk.W)
        self.entries_tree.column('Mood', width=120, stretch=tk.NO, anchor=tk.CENTER)
        
        # Scrollbar setup
        scrollbar_y = ttk.Scrollbar(list_container, orient=tk.VERTICAL, 
                                   command=self.entries_tree.yview)
        scrollbar_x = ttk.Scrollbar(list_container, orient=tk.HORIZONTAL, 
                                   command=self.entries_tree.xview)
        
        self.entries_tree.configure(yscrollcommand=scrollbar_y.set, 
                                   xscrollcommand=scrollbar_x.set)
        
        self.entries_tree.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)
        scrollbar_y.grid(row=0, column=1, sticky='ns', pady=10)
        scrollbar_x.grid(row=1, column=0, sticky='ew', padx=10)
        
        list_container.grid_rowconfigure(0, weight=1)
        list_container.grid_columnconfigure(0, weight=1)
        
        self.entries_tree.bind('<Double-Button-1>', self.view_entry_details)
        
        self.refresh_entries()
    
    def create_analytics_tab(self):
        """Create analytics tab with professional report formatting."""
        analytics_frame = tk.Frame(self.notebook, bg=self.COLORS['light_bg'])
        self.notebook.add(analytics_frame, text="📊 ANALYTICS")
        
        # Header
        header = tk.Frame(analytics_frame, bg=self.COLORS['light_bg'])
        header.pack(fill='x', padx=50, pady=20)
        
        tk.Label(header, text="📊 ANALYTICS",
                font=('Arial', 24, 'bold'), bg=self.COLORS['light_bg'], 
                fg=self.COLORS['primary']).pack(side=tk.LEFT)
        
        # Time Period Selection Frame
        period_frame = tk.Frame(header, bg=self.COLORS['light_bg'])
        period_frame.pack(side=tk.RIGHT)
        
        tk.Label(period_frame, text="Select Period:", font=('Arial', 10, 'bold'),
                 bg=self.COLORS['light_bg'], fg='#495057').pack(side=tk.LEFT, padx=(5, 5))
        
        period_options = ["All Time", "Last 90 Days", "Last 30 Days", "Last 7 Days", "Last 3 Days"] 
        self.period_var = tk.StringVar(value=period_options[0])
        self.period_combo = ttk.Combobox(period_frame, 
                                         textvariable=self.period_var,
                                         values=period_options, 
                                         state='readonly',
                                         font=('Arial', 10),
                                         width=15)
        self.period_combo.pack(side=tk.LEFT, padx=(0, 20), ipady=2)
        
        # Report area with professional border
        report_outer = tk.Frame(analytics_frame, bg=self.COLORS['primary'], 
                               relief=tk.RAISED, bd=2)
        report_outer.pack(fill='both', expand=True, padx=50, pady=(0, 20))
        
        report_container = tk.Frame(report_outer, bg=self.COLORS['card_bg'])
        report_container.pack(fill='both', expand=True, padx=3, pady=3)
        
        self.report_text = scrolledtext.ScrolledText(report_container, font=('Consolas', 10),
                                                     wrap=tk.WORD, bg=self.COLORS['light_bg'],
                                                     fg=self.COLORS['text_dark'], bd=0, 
                                                     relief=tk.FLAT,
                                                     insertbackground=self.COLORS['primary'],
                                                     padx=20, pady=20, 
                                                     selectbackground=self.COLORS['primary_light'])
        self.report_text.pack(fill='both', expand=True)
        
        # Configure text tags for rich formatting
        self.configure_report_tags()
        
        # Action buttons
        btn_frame = tk.Frame(analytics_frame, bg=self.COLORS['light_bg'])
        btn_frame.pack(pady=20)
        
        report_btn = self.create_button(btn_frame, "📈 GENERATE REPORT", 
                                        self.generate_report, self.COLORS['info'])
        report_btn.pack(side=tk.LEFT, padx=8)
        
        graph_btn = self.create_button(btn_frame, "📊 SHOW GRAPHS", 
                                       self.show_graphs, '#6f42c1')
        graph_btn.pack(side=tk.LEFT, padx=8)
        
        suggest_btn = self.create_button(btn_frame, "💡 GET SUGGESTIONS", 
                                         self.show_suggestions, '#fd7e14')
        suggest_btn.pack(side=tk.LEFT, padx=8)
    
    def configure_report_tags(self):
        """Configure text tags for professional report formatting."""
        # Main title
        self.report_text.tag_config('title', font=('Arial', 18, 'bold'), 
                                   foreground=self.COLORS['primary'], 
                                   spacing1=10, spacing3=10)
        
        # Section headers
        self.report_text.tag_config('header', font=('Arial', 14, 'bold'), 
                                   foreground=self.COLORS['primary_dark'], 
                                   spacing1=15, spacing3=8)
        
        # Sub headers
        self.report_text.tag_config('subheader', font=('Arial', 12, 'bold'), 
                                   foreground=self.COLORS['info'], 
                                   spacing1=10, spacing3=5)
        
        # Regular text
        self.report_text.tag_config('normal', font=('Arial', 11), 
                                   foreground=self.COLORS['text_dark'],
                                   spacing1=2, spacing3=2)
        
        # Highlighted stats
        self.report_text.tag_config('stat', font=('Consolas', 11, 'bold'), 
                                   foreground=self.COLORS['success'],
                                   spacing1=2, spacing3=2)
        
        # Warning/Important
        self.report_text.tag_config('warning', font=('Arial', 11, 'bold'), 
                                   foreground=self.COLORS['warning'],
                                   spacing1=2, spacing3=2)
        
        # Info boxes
        self.report_text.tag_config('info_box', font=('Arial', 10), 
                                   foreground='#0c5460',
                                   background='#d1ecf1',
                                   spacing1=5, spacing3=5,
                                   borderwidth=1, relief='solid')
        
        # Emoji indicators
        self.report_text.tag_config('emoji', font=('Arial', 14))
        
        # Divider line
        self.report_text.tag_config('divider', font=('Arial', 10), 
                                   foreground=self.COLORS['border'],
                                   spacing1=5, spacing3=5)
    
    def insert_formatted_report(self, report_data):
        """Insert report with professional formatting."""
        self.report_text.delete('1.0', tk.END)
        
        # Title
        self.report_text.insert(tk.END, "📊 MOOD ANALYSIS REPORT\n", 'title')
        self.report_text.insert(tk.END, "═" * 80 + "\n\n", 'divider')
        
        # Report Period
        period = self.period_var.get()
        self.report_text.insert(tk.END, f"📅 Period: ", 'subheader')
        self.report_text.insert(tk.END, f"{period}\n", 'stat')
        self.report_text.insert(tk.END, f"📝 Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n\n", 'normal')
        
        # Overview Section
        self.report_text.insert(tk.END, "📋 OVERVIEW\n", 'header')
        self.report_text.insert(tk.END, "─" * 80 + "\n", 'divider')
        
        if 'total_entries' in report_data:
            self.report_text.insert(tk.END, f"Total Entries: ", 'normal')
            self.report_text.insert(tk.END, f"{report_data['total_entries']}\n", 'stat')
        
        if 'date_range' in report_data:
            self.report_text.insert(tk.END, f"Date Range: ", 'normal')
            self.report_text.insert(tk.END, f"{report_data['date_range']}\n\n", 'stat')
        
        # Mood Distribution
        if 'mood_distribution' in report_data:
            self.report_text.insert(tk.END, "😊 MOOD DISTRIBUTION\n", 'header')
            self.report_text.insert(tk.END, "─" * 80 + "\n", 'divider')
            
            for mood, count in report_data['mood_distribution'].items():
                emoji = self.get_mood_emoji(mood)
                percentage = (count / report_data['total_entries'] * 100) if report_data['total_entries'] > 0 else 0
                
                self.report_text.insert(tk.END, f"{emoji} ", 'emoji')
                self.report_text.insert(tk.END, f"{mood.capitalize()}: ", 'normal')
                self.report_text.insert(tk.END, f"{count} entries ({percentage:.1f}%)\n", 'stat')
            
            self.report_text.insert(tk.END, "\n")
        
        # Sentiment Statistics
        if 'avg_sentiment' in report_data:
            self.report_text.insert(tk.END, "📈 SENTIMENT STATISTICS\n", 'header')
            self.report_text.insert(tk.END, "─" * 80 + "\n", 'divider')
            
            self.report_text.insert(tk.END, f"Average Sentiment Score: ", 'normal')
            self.report_text.insert(tk.END, f"{report_data['avg_sentiment']:.3f}\n", 'stat')
            
            if 'highest_score' in report_data:
                self.report_text.insert(tk.END, f"Highest Score: ", 'normal')
                self.report_text.insert(tk.END, f"{report_data['highest_score']:.3f}\n", 'stat')
            
            if 'lowest_score' in report_data:
                self.report_text.insert(tk.END, f"Lowest Score: ", 'normal')
                self.report_text.insert(tk.END, f"{report_data['lowest_score']:.3f}\n\n", 'stat')
        
        # Insights
        if 'insights' in report_data:
            self.report_text.insert(tk.END, "💡 KEY INSIGHTS\n", 'header')
            self.report_text.insert(tk.END, "─" * 80 + "\n", 'divider')
            
            for insight in report_data['insights']:
                self.report_text.insert(tk.END, f"• {insight}\n", 'normal')
            
            self.report_text.insert(tk.END, "\n")
        
        # Recommendations
        if 'recommendations' in report_data:
            self.report_text.insert(tk.END, "🎯 RECOMMENDATIONS\n", 'header')
            self.report_text.insert(tk.END, "─" * 80 + "\n", 'divider')
            
            for rec in report_data['recommendations']:
                self.report_text.insert(tk.END, f"✓ {rec}\n", 'info_box')
                self.report_text.insert(tk.END, "\n", 'normal')
        
        # Footer
        self.report_text.insert(tk.END, "\n" + "═" * 80 + "\n", 'divider')
        self.report_text.insert(tk.END, "💙 Keep journaling for better insights!\n", 'subheader')
    
    def get_mood_emoji(self, mood):
        """Get emoji for mood label."""
        mood_lower = mood.lower()
        if 'positive' in mood_lower:
            return "😊"
        elif 'negative' in mood_lower:
            return "😔"
        else:
            return "😐"
    
    def save_entry(self):
        """Save the current journal entry."""
        content = self.entry_text.get('1.0', tk.END).strip()
        
        if not content:
            messagebox.showwarning("Warning", "📝 Please write something before saving!")
            return
        
        try:
            score, label, emoji = self.analyzer.analyze_hybrid(content)
            
            entry = JournalEntry(
                entry_id=0,
                user_id=self.current_user.user_id,
                content=content
            )
            entry.set_sentiment(score, label, emoji)
            
            entry.entry_id = self.db.save_entry(entry)
            self.current_user.add_entry(entry)
            
            cleaned_label = label.replace('very_', '').capitalize()
            
            messagebox.showinfo("✅ Success", 
                              f"Entry saved successfully!\n\n"
                              f"📊 Mood detected: {emoji} {cleaned_label}\n"
                              f"🎯 Sentiment score: {score:.3f}")
            
            self.clear_entry()
            self.refresh_entries()
            
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to save entry: {str(e)}")
    
    def clear_entry(self):
        """Clear the entry text area."""
        self.entry_text.delete('1.0', tk.END)
    
    def apply_filters(self):
        """Apply the date and mood filters to the entries list."""
        self.refresh_entries()
    
    def clear_filters(self):
        """Clear all filter inputs and refresh the full entries list."""
        self.date_filter_entry.delete(0, tk.END)
        self.mood_filter_var.set("")
        self.refresh_entries()
    
    def refresh_entries(self):
        """Reload and display all entries in the Treeview."""
        self.load_user_entries()
        
        date_filter = self.date_filter_entry.get().strip()
        mood_filter = self.mood_filter_var.get().strip()
        
        filtered_entries = []
        for entry in self.current_user.entries:
            date_match = True
            if date_filter:
                entry_date_str = entry.timestamp.strftime('%Y-%m-%d')
                if date_filter not in entry_date_str:
                    date_match = False
            
            mood_match = True
            if mood_filter:
                internal_mood = entry.mood_label if entry.mood_label else "neutral"
                if mood_filter.lower() == "positive" and 'positive' not in internal_mood:
                    mood_match = False
                elif mood_filter.lower() == "negative" and 'negative' not in internal_mood:
                    mood_match = False
                elif mood_filter.lower() == "neutral" and 'neutral' not in internal_mood:
                    mood_match = False
            
            if date_match and mood_match:
                filtered_entries.append(entry)
        
        for item in self.entries_tree.get_children():
            self.entries_tree.delete(item)
        
        if not filtered_entries:
            self.entries_tree.insert('', tk.END, 
                                     values=("", "❌ No entries found matching the filter criteria.", ""), 
                                     tags=('no_entries',))
        else:
            for entry in filtered_entries:
                date_time = entry.timestamp.strftime('%Y-%m-%d %H:%M')
                
                display_content = entry.content
                if len(display_content) > 100:
                    display_content = display_content[:97] + "..."
                
                cleaned_mood_label = entry.mood_label.replace('very_', '').capitalize() if entry.mood_label else "Neutral"
                mood = f"{entry.mood_emoji} {cleaned_mood_label}"
                
                self.entries_tree.insert('', tk.END, 
                                         values=(date_time, display_content, mood), 
                                         tags=(entry.entry_id,))
    
    def view_entry_details(self, event):
        """Show detailed view of selected entry from Treeview."""
        selected_item = self.entries_tree.selection()
        if not selected_item:
            return
        
        item_id = selected_item[0]
        if 'no_entries' in self.entries_tree.item(item_id, 'tags'):
            return
        
        entry_id_tag = self.entries_tree.item(item_id, 'tags')[0]
        try:
            target_entry_id = int(entry_id_tag)
        except ValueError:
            return 
        
        entry = next((e for e in self.current_user.entries if e.entry_id == target_entry_id), None)
        
        if not entry:
            return 
        
        mood_label = entry.mood_label if entry.mood_label else "Neutral"
        mood_emoji = entry.mood_emoji if entry.mood_emoji else "😐"
        sentiment_score = entry.sentiment_score if entry.sentiment_score is not None else 0.0
        
        cleaned_mood_label = mood_label.replace('very_', '').capitalize()
        
        detail_window = tk.Toplevel(self.root)
        detail_window.title("📄 Entry Details")
        detail_window.geometry("900x700")
        detail_window.configure(bg=self.COLORS['light_bg'])
        detail_window.resizable(True, True)
        
        # Header
        header_frame = tk.Frame(detail_window, bg=self.COLORS['primary'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text=f"{mood_emoji}  {cleaned_mood_label.upper()}", 
                font=('Arial', 20, 'bold'), bg=self.COLORS['primary'], 
                fg='white').pack(expand=True)
        
        # Info cards
        info_container = tk.Frame(detail_window, bg=self.COLORS['light_bg'])
        info_container.pack(fill=tk.X, padx=50, pady=20)
        
        # Date card
        date_card = tk.Frame(info_container, bg=self.COLORS['primary_light'], 
                            relief=tk.RAISED, bd=1)
        date_card.pack(fill=tk.X, pady=5)
        
        tk.Label(date_card, text="📅 " + entry.timestamp.strftime('%A, %B %d, %Y'),
                font=('Arial', 11, 'bold'), bg=self.COLORS['primary_light'], 
                fg=self.COLORS['primary_dark']).pack(pady=8)
        
        tk.Label(date_card, text="⏰ " + entry.timestamp.strftime('%I:%M %p'),
                font=('Arial', 9), bg=self.COLORS['primary_light'], 
                fg=self.COLORS['primary']).pack(pady=(0, 8))
        
        # Score card
        score_card = tk.Frame(info_container, bg='#fff3cd', relief=tk.RAISED, bd=1)
        score_card.pack(fill=tk.X, pady=5)
        
        tk.Label(score_card, text=f"📊 Sentiment Score: {sentiment_score:.3f}",
                font=('Arial', 11, 'bold'), bg='#fff3cd', fg='#856404').pack(pady=10)
        
        # Content
        tk.Label(detail_window, text="📖 Journal Content",
                font=('Arial', 14, 'bold'), bg=self.COLORS['light_bg'], 
                fg=self.COLORS['primary']).pack(pady=(15, 10), padx=50, anchor='w')
        
        content_outer = tk.Frame(detail_window, bg=self.COLORS['primary'], 
                                relief=tk.RAISED, bd=1)
        content_outer.pack(fill='both', expand=True, padx=50, pady=(0, 20))
        
        content_container = tk.Frame(content_outer, bg=self.COLORS['card_bg'])
        content_container.pack(fill='both', expand=True, padx=2, pady=2)
        
        content_text = scrolledtext.ScrolledText(content_container, font=('Arial', 11),
                                                wrap=tk.WORD, bg=self.COLORS['card_bg'], 
                                                fg='#374151',
                                                bd=0, relief=tk.FLAT, padx=20, pady=15)
        content_text.pack(fill='both', expand=True)
        content_text.insert('1.0', entry.content)
        content_text.config(state=tk.DISABLED)
        
        # Action buttons
        action_frame = tk.Frame(detail_window, bg=self.COLORS['light_bg'])
        action_frame.pack(pady=20)
        
        edit_btn = self.create_button(action_frame, "✏️ EDIT", 
                                      lambda: self.edit_entry(entry, detail_window),
                                      self.COLORS['info'])
        edit_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = self.create_button(action_frame, "🗑️ DELETE", 
                                        lambda: self.delete_entry(entry, detail_window),
                                        self.COLORS['danger'])
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = self.create_button(action_frame, "✖️ CLOSE", 
                                       detail_window.destroy,
                                       self.COLORS['secondary'])
        close_btn.pack(side=tk.LEFT, padx=5)
    
    def generate_report(self):
        """Generate mood report based on selected time period."""
        if not self.current_user.entries:
            messagebox.showinfo("Info", "📝 No entries yet. Start journaling to see analytics!")
            return
        
        selected_period = self.period_var.get()
        days = None
        
        if selected_period == "Last 90 Days":
            days = 90
        elif selected_period == "Last 30 Days":
            days = 30
        elif selected_period == "Last 7 Days":
            days = 7
        elif selected_period == "Last 3 Days":
            days = 3
        
        filtered_entries = self.current_user.entries
        
        if days is not None:
            cutoff_date = datetime.now() - timedelta(days=days)
            filtered_entries = [e for e in self.current_user.entries if e.timestamp >= cutoff_date]
        
        if not filtered_entries:
            messagebox.showinfo("Info", f"📝 No entries found for the selected period: {selected_period}.")
            self.report_text.delete('1.0', tk.END)
            self.report_text.insert('1.0', f"No entries found for the selected period: {selected_period}.")
            return
        
        try:
            # Generate report data
            report_data = self.generate_report_data(filtered_entries, selected_period)
            
            # Display with professional formatting
            self.insert_formatted_report(report_data)
            
            messagebox.showinfo("Success", "📊 Report generated successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to generate report: {str(e)}")
    
    def generate_report_data(self, entries, period):
        """Generate structured report data from entries."""
        total = len(entries)
        
        # Calculate mood distribution
        mood_dist = {}
        sentiment_scores = []
        
        for entry in entries:
            mood = entry.mood_label.replace('very_', '').capitalize() if entry.mood_label else "Neutral"
            mood_dist[mood] = mood_dist.get(mood, 0) + 1
            
            if entry.sentiment_score is not None:
                sentiment_scores.append(entry.sentiment_score)
        
        # Calculate statistics
        avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0
        highest_score = max(sentiment_scores) if sentiment_scores else 0
        lowest_score = min(sentiment_scores) if sentiment_scores else 0
        
        # Generate insights
        insights = []
        if avg_sentiment > 0.3:
            insights.append("Your overall mood has been predominantly positive! 🌟")
        elif avg_sentiment < -0.3:
            insights.append("You've been experiencing some challenging times. Consider self-care activities. 💙")
        else:
            insights.append("Your mood has been balanced and neutral. 😊")
        
        if total >= 7:
            insights.append(f"Great job! You've been consistent with {total} entries. 📝")
        
        # Generate recommendations
        recommendations = []
        if avg_sentiment < 0:
            recommendations.append("Try journaling about positive moments in your day")
            recommendations.append("Consider meditation or mindfulness exercises")
            recommendations.append("Reach out to friends or loved ones")
        else:
            recommendations.append("Keep up the great work with regular journaling!")
            recommendations.append("Share your positivity with others")
        
        # Date range
        if entries:
            dates = [e.timestamp for e in entries]
            date_range = f"{min(dates).strftime('%Y-%m-%d')} to {max(dates).strftime('%Y-%m-%d')}"
        else:
            date_range = "N/A"
        
        return {
            'total_entries': total,
            'date_range': date_range,
            'mood_distribution': mood_dist,
            'avg_sentiment': avg_sentiment,
            'highest_score': highest_score,
            'lowest_score': lowest_score,
            'insights': insights,
            'recommendations': recommendations
        }
    
    def show_graphs(self):
        """Display mood graphs based on selected time period."""
        if not self.current_user.entries:
            messagebox.showinfo("Info", "📝 No entries yet. Start journaling to see graphs!")
            return
        
        selected_period = self.period_var.get()
        
        if selected_period == "Last 90 Days":
            days = 90
        elif selected_period == "Last 30 Days":
            days = 30
        elif selected_period == "Last 7 Days":
            days = 7
        elif selected_period == "Last 3 Days":
            days = 3
        else:
            days = 365 * 10
        
        cutoff_date = datetime.now() - timedelta(days=days)
        filtered_entries = [e for e in self.current_user.entries if e.timestamp >= cutoff_date]
        
        if not filtered_entries:
            messagebox.showinfo("Info", f"📝 No entries found for the selected period ({selected_period}) to plot graphs.")
            return
        
        try:
            days_for_plot = days if selected_period != "All Time" else None
            self.report_gen.plot_mood_trends(filtered_entries, days=days_for_plot) 
            self.report_gen.plot_mood_distribution(filtered_entries)
            self.report_gen.plot_weekly_comparison(filtered_entries)
            
            messagebox.showinfo("Graphs Generated", "📈 Check the displayed graphs!")
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to generate graphs: {str(e)}")
    
    def show_suggestions(self):
        """Show personalized suggestions."""
        if not self.current_user.entries:
            messagebox.showinfo("Info", "📝 No entries yet. Start journaling to get suggestions!")
            return
        
        try:
            recent = self.current_user.get_recent_entries(days=7)
            if recent:
                latest_mood = recent[0].mood_label if recent[0].mood_label else "neutral"
                suggestions = self.analyzer.suggest_positive_habits(latest_mood, recent)
                
                msg = "💡 Based on your recent mood:\n\n" + "\n".join(suggestions)
                messagebox.showinfo("Personalized Suggestions", msg)
            else:
                messagebox.showinfo("Info", "📝 Write more entries to get personalized suggestions!")
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to generate suggestions: {str(e)}")
    
    def export_entries(self):
        """Export entries to Excel file."""
        if not self.current_user.entries:
            messagebox.showinfo("Info", "📝 No entries to export!")
            return
        
        if pd:
            data = []
            for entry in self.current_user.entries:
                cleaned_label = entry.mood_label.replace('very_', '').capitalize() if entry.mood_label else "Neutral"
                data.append({
                    'Entry ID': entry.entry_id,
                    'Date & Time': entry.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                    'Mood Label': cleaned_label,
                    'Sentiment Score': entry.sentiment_score if entry.sentiment_score is not None else 0.0,
                    'Entry Content': entry.content
                })
            
            try:
                df = pd.DataFrame(data)
            except Exception:
                messagebox.showerror("Error", "❌ Could not create DataFrame.")
                return
            
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=f"{self.current_user.username}_Journal_Export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                title="Save Journal Entries as Excel File"
            )
            
            if not file_path:
                return
            
            try:
                df.to_excel(file_path, index=False, engine='openpyxl')
                messagebox.showinfo("Success", f"✅ Entries successfully exported to:\n{file_path}")
            except ImportError:
                messagebox.showerror("Error", "❌ Failed to export. Please install 'openpyxl': pip install openpyxl")
            except Exception as e:
                messagebox.showerror("Error", f"❌ Failed to export entries: {str(e)}")
        else:
            messagebox.showinfo("Export", "📤 To enable Excel export, install pandas and openpyxl:\npip install pandas openpyxl")
    
    def edit_entry(self, entry, detail_window):
        """Open edit window."""
        detail_window.destroy()
        
        edit_window = tk.Toplevel(self.root)
        edit_window.title("✏️ Edit Journal Entry")
        edit_window.geometry("900x700")
        edit_window.configure(bg=self.COLORS['light_bg'])
        edit_window.resizable(True, True)
        
        # Header
        header_frame = tk.Frame(edit_window, bg=self.COLORS['primary'], height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="✏️ Edit Journal Entry",
                font=('Arial', 18, 'bold'), bg=self.COLORS['primary'], 
                fg='white').pack(expand=True)
        
        # Main container
        main_container = tk.Frame(edit_window, bg=self.COLORS['light_bg'])
        main_container.pack(fill='both', expand=True, padx=50, pady=25)
        
        # Info
        tk.Label(main_container, 
                 text=f"📅 {entry.timestamp.strftime('%A, %B %d, %Y at %H:%M')}",
                 font=('Arial', 10), bg=self.COLORS['light_bg'], 
                 fg=self.COLORS['text_muted']).pack(pady=(0, 15))
        
        # Text area
        text_outer = tk.Frame(main_container, bg=self.COLORS['primary'], 
                             relief=tk.RAISED, bd=1)
        text_outer.pack(fill='both', expand=True)
        
        text_container = tk.Frame(text_outer, bg=self.COLORS['card_bg'], relief=tk.FLAT)
        text_container.pack(fill='both', expand=True, padx=2, pady=2)
        
        edit_text = scrolledtext.ScrolledText(text_container, font=('Arial', 12),
                                             wrap=tk.WORD, bg=self.COLORS['card_bg'], 
                                             fg='#374151',
                                             bd=0, relief=tk.FLAT, 
                                             insertbackground=self.COLORS['primary'],
                                             padx=20, pady=20, 
                                             selectbackground=self.COLORS['primary_light'])
        edit_text.pack(fill='both', expand=True)
        edit_text.insert('1.0', entry.content)
        edit_text.focus()
        
        # Buttons
        btn_frame = tk.Frame(main_container, bg=self.COLORS['light_bg'])
        btn_frame.pack(pady=20)
        
        def save_changes():
            new_content = edit_text.get('1.0', tk.END).strip()
            if not new_content:
                messagebox.showwarning("Warning", "❌ Entry cannot be empty!")
                return
            
            try:
                score, label, emoji = self.analyzer.analyze_hybrid(new_content)
                
                entry.content = new_content
                entry.set_sentiment(score, label, emoji)
                
                self.db.update_entry(entry)
                
                messagebox.showinfo("Success", "✅ Entry updated successfully!")
                edit_window.destroy()
                self.refresh_entries()
            except Exception as e:
                messagebox.showerror("Error", f"❌ Failed to update entry: {str(e)}")
        
        save_btn = self.create_button(btn_frame, "💾 SAVE CHANGES", save_changes,
                                      self.COLORS['success'])
        save_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = self.create_button(btn_frame, "✖️ CANCEL", edit_window.destroy,
                                        self.COLORS['secondary'])
        cancel_btn.pack(side=tk.LEFT, padx=10)
    
    def delete_entry(self, entry, detail_window):
        """Delete entry after confirmation."""
        result = messagebox.askyesno("Confirm Delete", 
                                    "⚠️ Are you sure you want to delete this entry?\n\n"
                                    "This action cannot be undone.",
                                    icon='warning')
        
        if result:
            try:
                self.db.delete_entry(entry.entry_id)
                self.current_user.entries.remove(entry)
                
                messagebox.showinfo("Success", "✅ Entry deleted successfully!")
                detail_window.destroy()
                self.refresh_entries()
            except Exception as e:
                messagebox.showerror("Error", f"❌ Failed to delete entry: {str(e)}")
    
    def delete_selected_entry(self):
        """Delete selected entry from Treeview."""
        selected_item = self.entries_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "⚠️ Please select an entry to delete!")
            return
        
        item_id = selected_item[0]
        if 'no_entries' in self.entries_tree.item(item_id, 'tags'):
            messagebox.showwarning("Warning", "⚠️ Invalid selection.")
            return
        
        entry_id_tag = self.entries_tree.item(item_id, 'tags')[0]
        try:
            target_entry_id = int(entry_id_tag)
        except ValueError:
            messagebox.showerror("Error", "❌ Could not find selected entry data.")
            return
        
        entry = next((e for e in self.current_user.entries if e.entry_id == target_entry_id), None)
        
        if not entry:
            messagebox.showerror("Error", "❌ Could not find selected entry data.")
            return
        
        mood_label = entry.mood_label if entry.mood_label else "Neutral"
        mood_emoji = entry.mood_emoji if entry.mood_emoji else "😐"
        
        cleaned_mood_label = mood_label.replace('very_', '').capitalize()
        
        result = messagebox.askyesno("Confirm Delete", 
                                    f"⚠️ Are you sure you want to delete this entry?\n\n"
                                    f"📅 Date: {entry.timestamp.strftime('%Y-%m-%d %H:%M')}\n"
                                    f"😊 Mood: {mood_emoji} {cleaned_mood_label}\n\n"
                                    "This action cannot be undone.",
                                    icon='warning')
        
        if result:
            try:
                self.db.delete_entry(entry.entry_id)
                self.current_user.entries.remove(entry)
                
                messagebox.showinfo("Success", "✅ Entry deleted successfully!")
                self.refresh_entries()
            except Exception as e:
                messagebox.showerror("Error", f"❌ Failed to delete entry: {str(e)}")
    
    def logout(self):
        """Logout current user."""
        result = messagebox.askyesno("Confirm Logout", 
                                    f"👋 Are you sure you want to logout, {self.current_user.username}?")
        
        if result:
            self.current_user = None
            
            for widget in self.root.winfo_children():
                widget.destroy()
            
            self.root.configure(bg='#4a7ba7')
            self.show_login()


def main():
    root = tk.Tk()
    app = JournalApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()