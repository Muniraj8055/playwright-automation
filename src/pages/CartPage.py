

class CartPage:

    def __init__(self,page):
        self.page = page
        self._checkout = page.locator('#checkout')
        self._page_title = page.locator('span.title')

    def click_checkout(self):
        return self._checkout.click()
    
    def page_title(self):
        return self._page_title