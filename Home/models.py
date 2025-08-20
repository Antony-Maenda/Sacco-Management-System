from django.db import models
from django.contrib.auth.models import User

# User Profile with additional SACCO member information
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    national_id = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    profile_complete = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username}'s Profile"


# Savings Model
class Saving(models.Model):
    member = models.ForeignKey(Profile, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_saved = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Savings by {self.member.user.username} - {self.amount}"


# Loan Model
class Loan(models.Model):
    member = models.ForeignKey(Profile, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    purpose = models.CharField(max_length=100)
    date_requested = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Loan for {self.member.user.username} - {self.amount}"


# Share Model
class Share(models.Model):
    member = models.ForeignKey(Profile, on_delete=models.CASCADE)
    share_units = models.PositiveIntegerField()
    date_purchased = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.user.username} - {self.share_units} shares"


# Dividend Model
class Dividend(models.Model):
    member = models.ForeignKey(Profile, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.PositiveIntegerField()
    date_issued = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dividend {self.amount} for {self.member.user.username} ({self.year})"

class Contact(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.title}"