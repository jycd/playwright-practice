import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config import Config

def test_valid_login(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    
    assert inventory_page.get_url() == "https://www.saucedemo.com/inventory.html"

def test_invalid_login(page):
    login_page = LoginPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, "wrong_password")
    
    assert login_page.get_error_message() == "Epic sadface: Username and password do not match any user in this service"

def test_locked_out_user(page):
    login_page = LoginPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.LOCKED_OUT_USER, Config.PASSWORD)
    
    assert login_page.get_error_message() == "Epic sadface: Sorry, this user has been locked out."

def test_empty_username(page):
    login_page = LoginPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login("", Config.PASSWORD)
    
    assert login_page.get_error_message() == "Epic sadface: Username is required"

def test_empty_password(page):
    login_page = LoginPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, "")
    
    assert login_page.get_error_message() == "Epic sadface: Password is required"