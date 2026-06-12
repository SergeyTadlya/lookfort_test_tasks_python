from dotenv import load_dotenv

from helpers import (
    BitrixSheetImporter,
    get_env_int,
    get_env_str,
    get_env_url,
)


if __name__ == '__main__':
    load_dotenv()
    sheet_importer_helper = BitrixSheetImporter(
        webhook_url=get_env_url('WEBHOOK_URL'),
        entity_type_id=get_env_int('ENTITY_TYPE_ID'),
        domain=get_env_url('DOMAIN')
    )
    report = sheet_importer_helper.generate_report(
        spreadsheet_id=get_env_str('SPREADSHEET_ID'),
        output_file='report/result.xls',
    )
    print(f'Report public url: {report}')
