
class Urls:
    url_main = 'https://qa-scooter.praktikum-services.ru/'# адрес главной страницы
    url_courier_create = f'{url_main}/api/v1/courier' # ручка создать курьера
    url_courier_login = f'{url_main}api/v1/courier/login'# ручка залогиниться для курьера
    url_list_of_orders = f'{url_main}/api/v1/orders'# ручка список заказов
    url_orders_create = f'{url_main}api/v1/orders'# ручка создания заказа