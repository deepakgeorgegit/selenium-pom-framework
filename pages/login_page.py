from selenium.webdriver.common.by import By
from pages.base_page import BasePage 
 
class LoginPage(BasePage):
    
    USERNAME_INPUT = (By.ID,"username")
    PASSWORD_INPUT = (By.ID,"password")
    LOGIN_BUTTON = (By.ID,"login")
    ERROR_MESSAGE = (By.ID,"error")
        
 

    def login(self,username,password):
        self.type(self.USERNAME,username)
        self.type(self.PASSWORD_INPUT,password)
        self.click(self.LOGIN_BUTTON)
     
    def is_error_visible(self):
        return self.is_visible(self.ERROR_MESSAGE)
  
    def get_error_text(self):
        return self.get_text(self.ERROR_MESSAGE)
