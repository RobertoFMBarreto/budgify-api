import re
from playwright.sync_api import Page, expect

import os
from playwright.sync_api import sync_playwright


import pytest
from playwright.sync_api import Playwright, APIRequestContext

user = "budgify@teste.com"
password = "Budgify12@"
token = ""

@pytest.fixture(scope="session")
def api_context():
    with sync_playwright() as p:
        context = p.request.new_context(
            base_url="http://77.54.1.149:6580"
        )

        login_data = {
            "email": "budgify@teste.com",
            "password": "Budgify12@"
        }

        response = context.post(
            "gateway/authentication/login",
            data = login_data,
            headers={"Content-Type": "application/json"}
        )

        refreshToken = response.json()["data"]["refreshToken"]
        token = response.json()["data"]["token"]

        print(token)

        yield {
                "context": context,
                "token" : token,
                "refresh_token": refreshToken
            }


def test_1(api_context):
    print(api_context["token"])
    assert True

