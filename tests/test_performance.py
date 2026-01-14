import pytest
import time
from pages.login_page import LoginPage
from config import Config

def test_login_performance(page):
    login_page = LoginPage(page)
    
    start_time = time.time()
    login_page.navigate(Config.BASE_URL)
    load_time = time.time() - start_time
    
    print(f"Page Load Time: {load_time:.4f} seconds")
    
    # Assert page load is under 2 seconds
    assert load_time < 2.0, f"Page load took too long: {load_time:.4f}s"
    
    start_time = time.time()
    login_page.login(Config.USERNAME, Config.PASSWORD)
    login_time = time.time() - start_time
    
    print(f"Login Time: {login_time:.4f} seconds")
    
    # Assert login is under 2 seconds
    assert login_time < 2.0, f"Login took too long: {login_time:.4f}s"