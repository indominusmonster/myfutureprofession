from django.contrib import admin
from carts.models import Cart

# admin.site.register(Cart)
# Register your models here.
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display =['user_display','product_display','quantity','created_timestamp']
    list_filter = ['created_timestamp','user','product__name']
    def user_display(self,obj):
        if obj.user:
            return str(obj.user)
        return 'Анонимный пользователь'
    def product_display(self,obj):
        return str(obj.product.name)
    
    user_display.short_description = "Пользователь"
    product_display.short_description = "Товар"

class CartTabAdmin(admin.TabularInline):
    model=Cart
    fields = 'product','quantity','created_timestamp'
    search_fields = 'product','quantity','created_timestamp'
    readonly_fields = ('created_timestamp',)
    extra=1