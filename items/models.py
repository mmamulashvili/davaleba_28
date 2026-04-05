from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    # Optional fields
    is_active = models.BooleanField(default=True)
    quantity = models.IntegerField(default=0)
    category = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name