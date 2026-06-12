from flask import Blueprint

from helpers import BitrixSheetImporter, get_env_int, get_env_str, get_env_url

task_two_bp = Blueprint('task_two', __name__)


@task_two_bp.get('/task_two')
def task_two():
    """Task two page"""

    sheet_importer_helper = BitrixSheetImporter(
        webhook_url=get_env_url('WEBHOOK_URL'),
        entity_type_id=get_env_int('ENTITY_TYPE_ID'),
        domain=get_env_url('DOMAIN')
    )
    report = sheet_importer_helper.generate_report(
        spreadsheet_id=get_env_str('SPREADSHEET_ID'),
        output_file='report/result.xls',
    )
    return f'''
        <h2>Export data in Excel from Bitrix</h2>
        <p>Report public url</p>
        <a target="blank" href="{report}">Excel</a>
    '''
