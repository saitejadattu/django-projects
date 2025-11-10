from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.
class Book(models.Model):
    name = models.CharField(max_length=20)
    price = models.IntegerField(default=1)
    stock = models.BooleanField(default=0)
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition = models.Q(price__gt=0),
                name = "price_get_0"
            ),
            models.CheckConstraint(
                condition = models.Q(stock__gt=0),
                name = "stock_get_0"
            )
        ]
    @property
    def in_stock(self) ->bool:
         return self.stock > 0
    

    
    def get_discount(self, discount_per):
        return self.price * (1 - discount_per / 100)

    def clean(self):
        if self.price < 0:
            raise ValidationError("Price cannot be negative")
        if self.stock < 0:
            raise ValidationError("Stock cannot be negative")
    
    def __str__(self):
        return self.name