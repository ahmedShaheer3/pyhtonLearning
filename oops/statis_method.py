class ChaiUtils:
  # static method are those methods which does not need object creating to use them
    @staticmethod
    def clean_ingredients(text):
        return [item.strip() for item in text.split(',')]
    

raw = " milk, sugar, tea leaves , water "

cleaned_ingredients = ChaiUtils.clean_ingredients(raw)

print(cleaned_ingredients)