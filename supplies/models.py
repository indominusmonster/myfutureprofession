from statistics import quantiles
from django.db import models
from django.urls import reverse

# Create your models here.
class Categories(models.Model):
    name =models.CharField(max_length=150,unique=True,verbose_name='название')
    slug =models.SlugField(max_length=200,unique=True,blank=True,null=True,verbose_name='URL')
    
    class Meta:
        db_table ='category'
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'
        ordering = ("id",)
    
    def __str__(self):
        return self.name

class Products(models.Model):

    name =models.CharField(max_length=150,unique=True,verbose_name='название')
    slug =models.SlugField(max_length=200,unique=True,blank=True,null=True,verbose_name='URL')
    description = models.TextField(blank=True,null=True,verbose_name='описание')
    image=models.ImageField(upload_to='supplies_images',blank=True,null=True,verbose_name='изображение')
    price=models.DecimalField(default=0.00,max_digits=7,decimal_places=2,verbose_name='цена')
    discount =models.DecimalField(default=0.00,max_digits=7,decimal_places=2,verbose_name='скидка в %')
    quantity = models.PositiveIntegerField(default=0,verbose_name='количество')
    category = models.ForeignKey(to=Categories,on_delete=models.PROTECT,verbose_name='категория')

    class Meta:
        db_table ='Supplie'
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ("id",)

    def __str__(self):
        return f"{self.quantity} - количество {self.name}"

    def display_id(self):
        return f"{self.id:05}"

    def get_absolute_url(self):
        return reverse("catalog:supplie", kwargs={"supplie_slug": self.slug})
    
    def discount_price(self):
        return round(self.price*(100-self.discount)/100,2)