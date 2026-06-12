import csv
import io
import os
import xml.sax.saxutils as saxutils

import requests
from flask import request

from helpers.bitrix import Bitrix24


class BitrixSheetImporter:
    def __init__(self, webhook_url: str, entity_type_id: int, domain: str):
        self.webhook_url: str = webhook_url
        self.entity_type_id: int = entity_type_id
        self.domain: str = domain

    def generate_report(self, spreadsheet_id: str, output_file: str) -> str:
        """Read Google Sheet, save CRM entities, export Excel, return public URL"""

        rows = self._read_google_sheet(spreadsheet_id)
        data = self._save_crm_entity(rows)
        self._export_excel(data, output_file)
        return f'{request.host_url.rstrip("/")}/{output_file}'

    def _read_google_sheet(self, spreadsheet_id: str) -> list[list[str]]:
        """Download Google Sheet as CSV and return non-header rows with both columns filled."""

        url = f'https://docs.google.com/spreadsheets/d/{spreadsheet_id}/export?format=csv'
        response = requests.get(url, allow_redirects=True, timeout=30)
        if response.status_code != 200:
            raise Exception(f'Cannot open CSV (HTTP {response.status_code})')
        reader = csv.reader(io.StringIO(response.content.decode('utf-8')))
        rows = []
        for row in reader:
            if len(row) >= 2 and row[0].strip() and row[1].strip():
                rows.append(row)
        return rows

    def _save_crm_entity(self, rows: list[list[str]]) -> list[list[str]]:
        """Create a CRM item for each row via Bitrix REST API and return result rows."""

        bitrix_helper = Bitrix24(self.webhook_url)
        data = []
        for row in rows:
            title = row[0].strip()
            assigned_by_id = int(row[1])
            result = bitrix_helper.make_request('crm.item.add', {
                'entityTypeId': self.entity_type_id,
                'fields': {
                    'title': title,
                    'assignedById': assigned_by_id,
                },
            })
            if not result['success']:
                link = result['error']
            else:
                item_id = result['data']['result']['item']['id']
                link = f'{self.domain}/crm/type/{self.entity_type_id}/details/{item_id}/'
            data.append([title, assigned_by_id, link])
        return data

    def _export_excel(self, rows: list[list], file_path: str) -> None:
        """Write rows to a SpreadsheetML XML file (opens in Excel)."""

        parts = [
            '<?xml version="1.0"?>',
            '<Workbook xmlns="urn:schemas-microsoft-com:office:spreadsheet">',
            '<Worksheet ss:Name="Sheet1"><Table>',
        ]
        for row in rows:
            parts.append('<Row>')
            for col in row:
                escaped = saxutils.escape(str(col))
                parts.append(f"<Cell><Data ss:Type='String'>{escaped}</Data></Cell>")
            parts.append('</Row>')
        parts.append('</Table></Worksheet></Workbook>')
        os.makedirs(os.path.dirname(file_path) or '.', exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(''.join(parts))
