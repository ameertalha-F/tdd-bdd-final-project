"""
Test Factory for Product Model
Creates fake product data for testing
"""
import factory
from factory.faker import Faker
from service.models import Product, Category

class ProductFactory(factory.Factory):
    """Creates fake products for testing"""

    class Meta:
        model = Product

    id = factory.Sequence(lambda n: n)
    name = Faker("word") 
    description = Faker("sentence", nb_words=6)
    price = Faker("pydecimal", left_digits=3, right_digits=2, positive=True)
    available = Faker("boolean", chance_of_getting_true=75)
    category = factory.Iterator([category for category in Category if category != Category.UNKNOWN])