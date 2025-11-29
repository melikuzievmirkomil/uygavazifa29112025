from django.db import models
class OTM(models.Model):
    title=models.CharField(max_length=255)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    address=models.CharField(max_length=255)
    date=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title

class Guruh(models.Model):
    name=models.CharField(max_length=255)
    specific=models.CharField(max_length=255)
    otm=models.ForeignKey(OTM, on_delete=models.CASCADE, related_name='guruhlar')
    date=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.name

class Student(models.Model):
    name=models.CharField(max_length=100)
    surname=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    age=models.PositiveIntegerField()
    photo=models.ImageField(upload_to='students/', null=True, blank=True)  # ✔ YO'Q EDI
    guruh=models.ForeignKey(Guruh, on_delete=models.CASCADE, related_name='studentlar', null=True, blank=True)
    description=models.TextField(null=True, blank=True)
    date=models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} {self.surname}"
