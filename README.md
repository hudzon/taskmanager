# Система управления тасками
REST API для управления задачами на Django REST Framework с аутентификацией OAuth2

## Что необходимо
* Docker Engine v29.5.2
* доступ до ресурсов докера

## Запуск тестов и приложения
docker-compose --profile ci up --build --exit-code-from test && docker-compose up --build -d

## Использование
* открыть в браузере http://127.0.0.1:8000/swagger/
* добавить пользователя с помощью АПИ /register/
* авторизоваться из под добавленного пользователя либо из под встроенного admin:adminpass