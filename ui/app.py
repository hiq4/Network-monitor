# ui/app.py
import tkinter as tk
from tkinter import ttk, messagebox
from export.pdf_exporter import PDFExporter

class AppUI:
    def __init__(self, root, storage, analyzer):
        self.root = root
        self.storage = storage
        self.analyzer = analyzer
        self.filter_text = tk.StringVar()  # لتخزين نص الفلتر
        self.setup_ui()

    def setup_ui(self):
        self.root.geometry("1200x800")
        self.root.title("Network Sentinel")

        # Top Frame (زر PDF + فلتر)
        frame = tk.Frame(self.root)
        frame.pack(fill="x", padx=20, pady=10)

        # زر Export PDF
        tk.Button(frame, text="📄 Export PDF", bg="#3498DB", fg="white",
                  command=self.export_pdf).pack(side="left", padx=10)

        # حقل الفلتر
        tk.Label(frame, text="Filter:").pack(side="left", padx=(20,5))
        tk.Entry(frame, textvariable=self.filter_text).pack(side="left", padx=5)
        tk.Button(frame, text="Apply Filter", command=self.apply_filter).pack(side="left", padx=5)

        # TreeView للباكتات
        columns = ("time","src","dst","info")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.upper())
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        # Label لأكثر دومين نشاط
        self.lbl_active = tk.Label(self.root, text="Active Session: Idle", font=("Segoe UI", 14))
        self.lbl_active.pack(pady=10)

        self.update_tree()
        self.update_active_session()

    def apply_filter(self):
        """تحديث الـ TreeView حسب نص الفلتر"""
        self.update_tree()

    def update_tree(self):
        filter_val = self.filter_text.get().lower()  # نص الفلتر
        for i in self.tree.get_children():
            self.tree.delete(i)

        for pkt in self.storage.packets[-200:]:  # آخر 200 packet
            time, src, dst, domain = pkt
            if not filter_val or filter_val in domain.lower():
                self.tree.insert("", "end", values=pkt)

        self.root.after(1000, self.update_tree)

    def update_active_session(self):
        active = self.analyzer.most_active_domain() or "Idle"
        self.lbl_active.config(text=f"Active Session: {active}")
        self.root.after(1000, self.update_active_session)

    def export_pdf(self):
        exporter = PDFExporter(self.storage, self.analyzer)
        file = exporter.export()
        messagebox.showinfo("PDF Saved", f"Saved to {file}")
