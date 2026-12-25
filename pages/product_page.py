from playwright.sync_api import expect
class productPage:
    def __init__(self,page):
        self.page = page
        
        self.product_name = page.locator(".inventory_item_name")
        self.add_to_cart_button = page.locator(".btn_inventory")
        self.cart_value = page.locator(".shopping_cart_badge")
    
    # def add_product_to_cart(self):
    #     expect(self.add_to_cart_button).to_have_count(6)
    #     print("Total products available:", self.add_to_cart_button.count())
    #     count = self.add_to_cart_button.count()
    #     print("loop started")
    #     for i in range(count):
    #         self.add_to_cart_button.nth(i).click()
    #     print("loop end")
    #     # self.add_to_cart_button.first.click()
    #     # print("Product added to cart:", self.product_name.first.text_content())
    #     expect(self.cart_value).to_have_text("6")
    #     # print("Cart value after adding product:", self.cart_value.text_content())
    #     print("badge 6")
        
    def add_product_by_name(self,product_name):
        product = self.page.locator(".inventory_item").filter(
        has_text=product_name)
        product.locator(".btn_inventory").click()
        print("Product added to cart:", product_name)
        
    def verify_cart_value(self,expected_value):    
        expect(self.cart_value).to_have_text(expected_value)
        print("Cart value after adding product:", self.cart_value.text_content())
            
             
    # def verify_product_name(self,product_name):
    #     expect(self.product_name).to_have_count(6)
    #     expect(self.product_name.first).to_have_text(product_name)
    #     print("First product name:", self.product_name.first.text_content())
    #     print("Total products available:", self.product_name.count())           
        
        