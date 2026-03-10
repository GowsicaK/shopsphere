from django.db import models

class Order(models.Model):

    product_id=models.IntegerField()
    user_id=models.IntegerField()
    price=models.FloatField()
    status=models.CharField(max_length=100)