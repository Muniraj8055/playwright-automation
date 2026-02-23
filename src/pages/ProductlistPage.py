class ProductList:
    
    def __init__(self,page):
        self.page = page
        self._products_header = page.locator('span.title')
        self._hamburger_menu = page.locator('#react-burger-menu-btn')
        self._logout = page.locator('#logout_sidebar_link')
        self._cart_icon = page.locator('a.shopping_cart_link')
       
    @property
    def product_header(self):
        return self._products_header
    
    def click_hamburger(self):
        return self._hamburger_menu.click()

    def click_logout(self):
        return self._logout.click()
    
    def add_to_cart_loc(self,product):
        return self.page.locator(f'''//div[text()='{product}']/ancestor::div[@class="inventory_item"]/descendant::div[@class="pricebar"]/button[starts-with(@id,"add-to-cart")]''')
    
    def add_to_cart(self,product):
        return self.add_to_cart_loc(product).click()
    
    def remove_from_cart_loc(self,product):
        return self.page.locator(f'''//div[text()='{product}']/ancestor::div[@class="inventory_item"]/descendant::div[@class="pricebar"]/button[starts-with(@id,"remove")]''')
    
    def remove_from_cart(self,product):
        return self.remove_from_cart_loc(product).click()

    @property
    def product_count(self):
        return self.page.locator('span.shopping_cart_badge')
    
    def click_on_cart(self):
        return self._cart_icon.click()

