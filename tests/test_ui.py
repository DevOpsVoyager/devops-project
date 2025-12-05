from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest
import time
from app import app
import threading

@pytest.fixture(scope="module")
def browser():
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def server():
    thread = threading.Thread(target=app.run, kwargs={'debug': False, 'use_reloader': False})
    thread.daemon = True
    thread.start()
    time.sleep(1)  # Wait for server to start

def test_add_todo(browser, server):
    browser.get("http://localhost:5000")
    input_field = browser.find_element("name", "task")
    input_field.send_keys("Test Todo")
    input_field.submit()
    time.sleep(1)
    assert "Test Todo" in browser.page_source