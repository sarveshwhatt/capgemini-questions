class Solution:
    def unique_products(self, products):
        result = []
        
        for item in products:
            if products.count(item) == 1:
                result.append(item)
        
        return result