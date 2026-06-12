from concurrent.futures import ThreadPoolExecutor

import requests


class Bitrix24:
    def __init__(self, webhook_url: str):
        self.webhook = webhook_url

    def _make_request(self, endpoint: str, params: dict) -> dict:
        """Send a POST request to the given endpoint and return a result dict"""

        try:
            response = requests.post(f'{self.webhook}/{endpoint}', json=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            if 'error' in data:
                return {'success': False, 'error': f'Bitrix24 [{data["error"]}]: {data.get("error_description", "")}'}
            return {'success': True, 'data': data}
        except requests.exceptions.Timeout:
            return {'success': False, 'error': f'Timeout for "{endpoint}"'}
        except requests.exceptions.ConnectionError as e:
            return {'success': False, 'error': f'Connection error for "{endpoint}": {e}'}
        except requests.exceptions.HTTPError as e:
            return {'success': False, 'error': f'HTTP for "{endpoint}": {e}'}
        except ValueError:
            return {'success': False, 'error': f'Invalid JSON for"{endpoint}"'}
        except Exception as e:
            return {'success': False, 'error': f'Error for "{endpoint}": {e}'}

    def _fetch_company_ids_page(self, filters: dict, start: int) -> list:
        """Fetch a single page of company IDs starting at the given offset"""

        result = self._make_request('crm.company.list', {'filter': filters, 'select': ['ID'], 'start': start})
        if not result['success']:
            raise RuntimeError(result['error'])
        return [int(item['ID']) for item in result['data'].get('result', [])]

    def get_company_ids_by_filter(self, filters: dict) -> list:
        """Return all company IDs matching the given filter with fetching pages"""

        first = self._make_request('crm.company.list', {'filter': filters, 'select': ['ID'], 'start': 0})
        if not first['success']:
            raise RuntimeError(first['error'])
        total = int(first['data'].get('total', 0))
        # fetch all pages concurrently
        with ThreadPoolExecutor(max_workers=10) as executor:
            pages = list(executor.map(
                lambda s: self._fetch_company_ids_page(filters, s),
                range(0, total, 50)
            ))
        return sum(pages, [])
