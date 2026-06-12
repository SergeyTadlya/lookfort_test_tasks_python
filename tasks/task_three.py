from flask import Blueprint, request, jsonify

from helpers import Bitrix24, get_env_int, get_env_url

task_three_bp = Blueprint('task_three', __name__)


@task_three_bp.get('/companies')
def api_endpoint():
    """
    Return company IDs assigned to the given managers.
    Query param: manager_ids (comma-separated integers)
    """

    try:
        raw = request.args.get('manager_ids', '')
        if not raw:
            return jsonify({'error': 'manager_ids is required'}), 400
        manager_ids = [int(i) for i in raw.split(',') if i.strip()]
        bitrix_helper = Bitrix24(webhook_url=get_env_url('WEBHOOK_URL'))
        company_ids = bitrix_helper.get_company_ids_by_filter({'ASSIGNED_BY_ID': manager_ids})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

    return jsonify({'company_ids': company_ids})


@task_three_bp.get('/task_three')
def task_three():
    """Task three page"""

    id_one = get_env_int('RESPONSIBLE_ID_ONE')
    id_two = get_env_int('RESPONSIBLE_ID_TWO')
    endpoint = f'/companies?manager_ids={id_one},{id_two}'
    return f'''
        <h2>Companies API</h2>
        <p>Returns company IDs assigned to the given managers.</p>
        <h3>Endpoint</h3>
        <code>GET {endpoint}</code>
        <h3>Example</h3>
        <a target="blank" href="{endpoint}">Complete the request</a>
        <h3>Response</h3>
        <pre>{{"company_ids": [101, 204, 378]}}</pre>
    '''
