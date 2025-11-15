import re
from playwright.sync_api import Page, expect

import os
from playwright.sync_api import sync_playwright


import pytest
from playwright.sync_api import Playwright, APIRequestContext

@pytest.fixture(scope="session")
def api_context():
    with sync_playwright() as p:
        # We first create a login context to be fetch the authorization token as a pre-requisite
        context_login = p.request.new_context (
            base_url="http://77.54.1.149:6580",
        )

        login_data = {
            "email": "budgify@teste.com",
            "password": "Budgify12@"
        }

        response = context_login.post(
            "gateway/authentication/login",
            data = login_data,
            headers={"Content-Type": "application/json"}
        )

        responseBody = response.json()["data"]

        #now that we have the token inside the data, we can create another context for our user group test cases
        context_userGroup = p.request.new_context(
            base_url="http://77.54.1.149:6580",
            extra_http_headers= {
            "Authorization": f"Bearer {responseBody['token']}",
            "Accept": "application/json",
            }
        )

        #we return our context with the authorization token in the header
        yield context_userGroup

def test_create_user_group(api_context : APIRequestContext):
       response = api_context.post(
            "gateway/accounts/user/user-group",
            data = {"name": "teste" },
        )
       assert response.ok
       assert response.json()["status"] == 200
       assert response.json()["message"] == "User group added successfully"


       get = api_context.get("gateway/accounts/user/user-group")
       assert get.ok
       assert get.json()["data"]["name"] == "teste"
       #falta garantir os outros requesitos deste teste

def test_create_user_group_while_inside_group(api_context : APIRequestContext):
    response = api_context.post(
            "gateway/accounts/user/user-group",
            data = {"name": "teste" },
    )
    assert response.json()["status"] == 400
    assert response.json()["message"] == "User already has group"

def test_add_user_to_group(api_context : APIRequestContext):
    response = api_context.post(
        "gateway/accounts/manager/user-group/users",
        data = {"email": "testePass@teste.com" },
    )
    #assert response.json()["status"] == 200
    print(response)
    #assert response.json()["message"] == 

