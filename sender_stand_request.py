import requests

import configuration


def create_order(body):
    return requests.post(
        configuration.BASE_URL + configuration.CREATE_ORDER,
        json=body
    )


def get_order(track):
    return requests.get(
        configuration.BASE_URL + configuration.GET_ORDER_BY_TRACK,
        params={"t": track}
    )