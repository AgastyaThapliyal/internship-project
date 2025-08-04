import pandas as pd
from fpdf import FPDF

# Load the data
df = pd.read_csv("sales_data.csv")

# === Analysis ===
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
region_wise = df.groupby("Region")["Sales"].sum()

# === PDF Report ===
class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "Sales Report", ln=True, align="C")

    def add_body(self, total, average, regional_data):
        self.set_font("Arial", "", 12)
        self.ln(10)
        self.cell(0, 10, f"Total Sales: ₹{total:.2f}", ln=True)
        self.cell(0, 10, f"Average Sales: ₹{average:.2f}", ln=True)

        self.ln(5)
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "Sales by Region:", ln=True)
        self.set_font("Arial", "", 12)

        for region, value in regional_data.items():
            self.cell(0, 10, f"{region}: ₹{value}", ln=True)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

# Generate PDF
pdf = PDFReport()
pdf.add_page()
pdf.add_body(total_sales, average_sales, region_wise)
pdf.output("sample_report.pdf")
print("✅ Report generated as sample_report.pdf")
