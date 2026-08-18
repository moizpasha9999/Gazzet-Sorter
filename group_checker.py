
from selenium import webdriver
from selenium.webdriver import chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
import undetected_chromedriver as uc
from bs4 import BeautifulSoup, BeautifulStoneSoup
import time
import requests
from PIL import Image
from io import BytesIO
import google.generativeai as genai
from selenium.webdriver.chrome.options import Options

class Results_Extractor():
    def __init__(self, url):
         self.driver=self.initialize_browser(headless=False)
         self.temp_driver=self.initialize_browser(headless=False)
         self.url=url
         self.driver.get(self.url)
         
    def reset_browser(self, driver):
        driver.delete_all_cookies()
        driver.execute_script('window.localStorage.clear();')
        driver.execute_script('window.sessionStorage.clear();')
        
    def initialize_browser(self, headless=False):
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        driver = uc.Chrome(options=chrome_options)
        #driver.implicitly_wait(5)
        return driver
    def get_rollno(self):
        file = open("11th result sorted.txt", "r")
        data=(file.read()).split("\n")
        data_split= [x.split() for x in data][:40]
        self.roll_nos=[]
        for x in data_split:
            for ch in x:
                if ch.split(":")[0].isdigit() and len(ch.split(":")[0])==6:
                    self.roll_nos.append(ch.split(":")[0])
        print(self.roll_nos)
        self.get_result()
        
    def get_result(self):
        for roll_no in self.roll_nos[:1]:
            roll_no_entry = self.driver.find_element(By.ID, "ViewResultHSSC_PI_txtRollNo")
            roll_no_entry.send_keys(roll_no)
            captch = self.get_image_source()

    def get_image_source(self):
        t1=time.time()
        html_code = self.driver.page_source
        soup= BeautifulSoup(html_code, 'html.parser')
        print(soup.find_all('img'))
        img_src = "https://results.bisebwp.pk/"+((soup.find_all('img')[2])['src'])
        t2=time.time()
        print("Step 1 completed, "+ str(t2-t1)+ "s")
        print(img_src)
        self.captcha_text_extraction(img_src)

    def captcha_text_extraction(self, img_src, prompt="Extract only sum of  the digits shown in this CAPTCHA image. Return only the digits with no other text. Only plain digits"):
        t1=time.time()
        self.temp_driver.get("https://www.google.com/?olud")
        '''
        WebDriverWait(self.temp_driver,15).until(EC.presence_of_element_located((By.CSS_SELECTOR, "svg.Gdd5U")))
        camera_button= self.temp_driver.find_element(By.CSS_SELECTOR, "svg.Gdd5U")
        camera_button.click()
        '''
        WebDriverWait(self.temp_driver,15).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input.cB9M7")))
        paste_link= self.temp_driver.find_element(By.CSS_SELECTOR, "input.cB9M7")
        paste_link.click()
        paste_link.send_keys(img_src)
        paste_link.send_keys(Keys.RETURN)
        WebDriverWait(self.temp_driver,15).until(EC.presence_of_element_located((By.ID, "APjFqb")))
        query= self.temp_driver.find_element(By.ID, "APjFqb")
        query.send_keys(prompt)
        query.send_keys(Keys.RETURN)
        WebDriverWait(self.temp_driver,15).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.rPeykc")))
        captcha_text=self.temp_driver.find_element(By.CSS_SELECTOR, "div.WaaZC")
        child_elements= captcha_text.find_elements(By.CSS_SELECTOR, "*")
        for child in child_elements:
            if child.is_displayed():
                captcha=(child.text)
        self.reset_browser(self.temp_driver)
        t2=time.time()
        print("Step 2 completed, " + str(t2-t1)+'s')
        print(captcha)
        self.get_result_html(captcha)

Results_Extractor("https://www.bisebwp.edu.pk/").get_rollno()