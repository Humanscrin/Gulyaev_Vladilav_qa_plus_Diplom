# Владислав Гуляев, 45-я когорта — Финальный проект. Инженер по тестированию плюс
import data
import sender_stand_request


def test_get_order_by_track():
    create_response = sender_stand_request.create_order(data.order_body)

    track = create_response.json()["track"]

    get_response = sender_stand_request.get_order(track)

    assert get_response.status_code == 200