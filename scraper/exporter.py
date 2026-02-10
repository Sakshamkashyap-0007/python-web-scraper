import pandas as pd
import openpyxl
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font
import logging
import os
from datetime import datetime

logger = logging.getLogger("scraper.exporter")


def export_to_excel(df, output_dir="output", timestamped=False):
    """
    Export DataFrame to Excel with formatting.
    Args:
        df (pd.DataFrame): Data to export.
        output_dir (str): Directory to save file.
        timestamped (bool): If True, add timestamp to filename.
    Returns:
        str: Path to saved file.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    filename = "scraped_data.xlsx"
    if timestamped:
        filename = f"scraped_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    filepath = os.path.join(output_dir, filename)
    df.to_excel(filepath, index=False)
    # Formatting
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active
    # Header formatting
    for cell in ws[1]:
        cell.font = Font(bold=True)
    # Auto-adjust column width
    for col in ws.columns:
        max_length = max(len(str(cell.value)) for cell in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = max_length + 2
    wb.save(filepath)
    logger.info(f"Data exported to {filepath}")
    return filepath
