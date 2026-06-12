from dotenv import load_dotenv

from helpers import (
    Bitrix24,
    get_env_int,
    get_env_url
)


if __name__ == '__main__':
    load_dotenv()
    webhook_url = get_env_url('WEBHOOK_URL')
    responsible_id_one = get_env_int('RESPONSIBLE_ID_ONE')
    responsible_id_two = get_env_int('RESPONSIBLE_ID_TWO')

    bitrix = Bitrix24(webhook_url)

    # get company ids by one responsible
    ids_one = bitrix.get_company_ids_by_filter({'ASSIGNED_BY_ID': responsible_id_one})
    print(f'[one responsible] Total: {len(ids_one)} | IDs: {ids_one}')

    # get company ids by several responsible
    ids_two = bitrix.get_company_ids_by_filter({'ASSIGNED_BY_ID': [responsible_id_one, responsible_id_two]})
    print(f'[several responsible] Total: {len(ids_two)} | IDs: {ids_two}')

    # get company ids by responsible by their id range
    ids_range = bitrix.get_company_ids_by_filter({
        '>=ASSIGNED_BY_ID': responsible_id_one,
        '<=ASSIGNED_BY_ID': responsible_id_two
    })
    print(f'[responsible ID range] Total: {len(ids_range)} | IDs: {ids_range}')
