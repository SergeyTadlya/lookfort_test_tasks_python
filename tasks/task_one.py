from flask import Blueprint

from helpers import Bitrix24, get_env_int, get_env_url

task_one_bp = Blueprint('task_one', __name__)


@task_one_bp.get('/task_one')
def task_one():
    """Task one page"""

    webhook_url = get_env_url('WEBHOOK_URL')
    responsible_id_one = get_env_int('RESPONSIBLE_ID_ONE')
    responsible_id_two = get_env_int('RESPONSIBLE_ID_TWO')

    bitrix = Bitrix24(webhook_url)
    ids_one = bitrix.get_company_ids_by_filter({'ASSIGNED_BY_ID': responsible_id_one})
    ids_two = bitrix.get_company_ids_by_filter({'ASSIGNED_BY_ID': [responsible_id_one, responsible_id_two]})
    ids_range = bitrix.get_company_ids_by_filter({
        '>=ASSIGNED_BY_ID': responsible_id_one,
        '<=ASSIGNED_BY_ID': responsible_id_two
    })
    return f'''
        <h2>Company IDs list by same filter</h2>
        <p>Company IDs by one responsible</p>
        <pre>Total: {len(ids_one)} | IDs: {ids_one}</pre>
        <p>Company IDs by several responsible</p>
        <pre>Total: {len(ids_two)} | IDs: {ids_two}</pre>
        <p>Company IDs by responsible by their id range</p>
        <pre>Total: {len(ids_range)} | IDs: {ids_range}</pre>
    '''
