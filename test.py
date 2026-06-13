from mini21 import calulate_total_price_and_sale, check_the_list_is_empty

def test_empty_devices_list():
    list = []
    assert check_the_list_is_empty(list) is True 
    
def test_financials_with_discount():
    list = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 15000, 'new_index': 45000, 'status': 'Normal'},
        {'id': 'M01', 'location': 'Mechanical Shop B', 'old_index': 16000, 'new_index': 46000, 'status': 'Normal'}
    ]
    assert calulate_total_price_and_sale(list)[1] == (0.03)
    
def test_financials_no_discount():
    list = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1500, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M01', 'location': 'Mechanical Shop B', 'old_index': 1600, 'new_index': 4600, 'status': 'Normal'}
    ]
    assert calulate_total_price_and_sale(list)[1] == (0)