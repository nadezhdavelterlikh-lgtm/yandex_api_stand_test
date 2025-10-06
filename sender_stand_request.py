# Импорт настроек из модуля configuration, который содержит параметры конфигурации, такие как URL сервиса
import configuration

# Импорт библиотеки requests для выполнения HTTP-запросов
import requests

# Импорт данных запроса из модуля data, в котором определены заголовки и тело запроса
import data
# Глобальная переменная для хранения токена
auth_token = None

# Определение функции post_new_user для отправки POST-запроса на создание нового пользователя
def post_new_user(body):
    # Выполнение POST-запроса с использованием URL из конфигурационного файла, тела запроса и заголовков
    # URL_SERVICE и CREATE_USER_PATH объединяются для формирования полного URL для запроса
    # json=body используется для отправки данных пользователя в формате JSON
    # headers=data.headers устанавливает заголовки запроса из модуля data
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)
# Определение функции для отправки POST-запроса на создание нового набора пользователя
def post_new_client_kit(kit_body, auth_token):
# Отправка POST-запроса с использованием URL из конфигурации, данных о наименовании набора и заголовков
# Используем authToken созданного пользователя
# Возвращается обьект ответа, полученный от сервера    
    headers = data.headers.copy()
    headers['Authorization'] = 'Bearer ' + auth_token
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_KITS, 
                             json=kit_body, 
                             headers=headers
                             )  
# Получение token пользователя
def get_new_user_token():
    response = post_new_user(data.user_body)
    return response.json().get("authToken") 