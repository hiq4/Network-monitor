# export/pdf_exporter.py
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import datetime

class PDFExporter:
    def __init__(self, storage, analyzer):
        self.storage = storage
        self.analyzer = analyzer

    def export(self):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"network_report_{timestamp}.pdf"
        doc = SimpleDocTemplate(filename, pagesize=A4)
        elements = []

        styles = getSampleStyleSheet()
        elements.append(Paragraph("Network Sentinel Report", styles['Title']))
        elements.append(Spacer(1,12))
        elements.append(Paragraph(f"Generated: {datetime.datetime.now()}", styles['Normal']))
        elements.append(Spacer(1,12))

        # --------- Top Domains Table ---------
        top_list = self.analyzer.top_domains(limit=10)  # ترجع list of tuples [('YouTube', 20), ...]
        data = [["Domain", "Packet Count"]] + top_list  # نستخدمها مباشرة بدون .values

        table = Table(data, hAlign='LEFT')
        table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.gray),
            ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOTTOMPADDING', (0,0), (-1,0), 6),
            ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ]))
        elements.append(Paragraph("Top Domains by Packet Count:", styles['Heading2']))
        elements.append(table)
        elements.append(Spacer(1,12))

        # --------- Recent Packets Table ---------
        packets_data = [["Time","Src","Dst","Domain"]] + self.storage.packets[-200:]  # آخر 200 باكت
        packets_table = Table(packets_data, hAlign='LEFT')
        packets_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
            ('GRID', (0,0), (-1,-1), 0.25, colors.black),
            ('FONTSIZE', (0,0), (-1,-1), 8),
        ]))
        elements.append(Paragraph("Recent Packets:", styles['Heading2']))
        elements.append(packets_table)

        # --------- إنشاء PDF ---------
        doc.build(elements)
        return filename
