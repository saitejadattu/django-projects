from django.db import models

# Create your models here.

class Review(models.Model):
    complaint = models.CharField(null=True)
    count = models.IntegerField(null=True)
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition = models.Q(count__gt=0),
                name = "count_gt_0"
            )
        ]

