from pages.ProductlistPage import ProductList


class LoginPage:

    def __init__(self,page):
        self.page = page
        self._username =  page.get_by_placeholder('Username')
        self._password = page.get_by_placeholder('Password')
        self._login_btn = page.locator('#login-button')
        self._err_msg_loc = page.locator('//h3[@data-test="error"]')

     

    def enter_username(self,u_name):
        self._username.clear()
        self._username.fill(u_name)
    
    def enter_password(self,pswd):
        self._password.clear()
        self._password.fill(pswd)
    
    def click_login_btn(self):
        self._login_btn.click()
    
    @property
    def login_btn(self):
        return self._login_btn
    

    def do_login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_btn()
        return ProductList(self.page)
