import json
from app import create_app
from app.models import init_storage


def setup_function():
    # перед каждым тестом очищаем "БД"
    init_storage()


def create_client():
    app = create_app()
    app.testing = True
    return app.test_client()


def test_register_and_login_success():
    client = create_client()

    # Регистрация
    resp = client.post("/auth/register", json={
        "username": "alice",
        "password": "secret"
    })
    assert resp.status_code == 201

    # Логин
    resp = client.post("/auth/login", json={
        "username": "alice",
        "password": "secret"
    })
    assert resp.status_code == 200
    assert resp.get_json()["message"] == "login successful"


def test_register_existing_user():
    client = create_client()

    client.post("/auth/register", json={"username": "bob", "password": "pass123"})
    
    # Повторная регистрация того же пользователя
    resp = client.post("/auth/register", json={"username": "bob", "password": "pass123"})
    assert resp.status_code == 409


def test_change_password_success():
    client = create_client()

    # Регистрируем пользователя
    client.post("/auth/register", json={"username": "carol", "password": "old"})

    # Меняем пароль
    resp = client.post("/auth/change-password", json={
        "username": "carol",
        "old_password": "old",
        "new_password": "newpass"
    })
    assert resp.status_code == 200

    # Логин с новым паролем
    resp = client.post("/auth/login", json={
        "username": "carol",
        "password": "newpass"
    })
    assert resp.status_code == 200
