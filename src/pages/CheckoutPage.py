

class CheckoutPage:

    def __init__(self,page):
        self.page = page
        self._first_name = page.get_by_placeholder('First Name')
        self._last_name = page.get_by_placeholder('Last Name')
        self._postal_code = page.get_by_placeholder('Zip/Postal Code')
        self._continue_btn = page.locator('#continue')
        self._finish_btn = page.locator('#finish')
        self._confirm_msg = page.locator('h2.complete-header')

    def enter_firstname(self,f_name):
        self._first_name.clear()
        self._first_name.fill(f_name)
    
    def enter_last_name(self,l_name):
        self._last_name.clear()
        self._last_name.fill(l_name)

    def enter_postal_code(self,code):
        self._postal_code.clear()
        self._postal_code.fill(code)

    def enter_details(self,f_name,l_name,code):
        self.enter_firstname(f_name)
        self.enter_last_name(l_name)
        self.enter_postal_code(code)

    
    def click_continue(self):
        return self._continue_btn.click()
    
    def click_finish(self):
        return self._finish_btn.click()

