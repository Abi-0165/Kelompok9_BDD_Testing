import unittest
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestTodoList(unittest.TestCase):
    def setUp(self):
        # Inisialisasi ChromeDriver
        self.driver = webdriver.Chrome()
        self.base_url = "http://127.0.0.1:5000/"

        # Reset data sebelum test
        requests.get(self.base_url + "clear")


    def test_delete_task(self):
        driver = self.driver
        driver.get(self.base_url)

        # GIVEN: Tambahkan satu tugas dulu
        driver.find_element(By.NAME, "task").send_keys("Belajar PPL Teori")
        driver.find_element(By.XPATH, "//button[text()='Add']").click()
        time.sleep(1)

        # WHEN: Klik tombol Delete
        delete_button = driver.find_element(By.XPATH, "//button[text()='Delete']")
        delete_button.click()
        time.sleep(1)

        # THEN: Pastikan tugas hilang
        page_source = driver.page_source
        self.assertNotIn("Belajar PPL Teori", page_source)
        print("Hapus tugas berhasil!")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
