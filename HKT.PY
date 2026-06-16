import logging
logging.basicConfig(level=logging.INFO,format="%(levelname)s: %(message)s")
logger=logging.getLogger(__name__)
def get_shipping_rate(shipping_method:str,distance:int)->float:
    logger.info(f"Tính phí cho phương thức {shipping_method} với khoảng cách {distance} km")
    if distance<=0:
        raise ValueError("Distance must be positive")
    if shipping_method=="standard":
        base_rate=15000
    elif shipping_method=="express":
        base_rate=30000
    elif shipping_method=="next_day":
        base_rate=50000
    else:
        base_rate=20000
    if distance>=20:
        base_rate+=10000
    return base_rate
def calculate_final_shipping(weight:float,distance:int,shipping_method:str)->float:
    if weight<0:
        raise ValueError("Weight must be non-negative")
    base_rate=get_shipping_rate(shipping_method,distance)
    total_cost=base_rate+(weight*2000)
    logger.info(f"Tổng phí vận chuyển = {total_cost}")
    return total_cost
if __name__=="__main__":
    print(calculate_final_shipping(3.5,25,"express"))
    try:
        print(calculate_final_shipping(2.0,-5,"standard"))
    except ValueError as e:
        logger.error(e)
