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

    def test_add_task(self):
        driver = self.driver
        driver.get(self.base_url)

        # GIVEN: Berada di halaman utama
        self.assertIn("To-Do List", driver.title)

        # WHEN: Isi form dan klik tombol Add
        driver.find_element(By.NAME, "task").send_keys("Belajar PPL Teori")
        driver.find_element(By.XPATH, "//button[text()='Add']").click()

        time.sleep(1)  # beri waktu reload halaman

        # THEN: Pastikan tugas muncul
        page_source = driver.page_source
        self.assertIn("Belajar PPL Teori", page_source)
        print("Tambah tugas berhasil!")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
