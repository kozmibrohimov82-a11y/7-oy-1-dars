from django.contrib import admin
from .models import *
from django.utils.safestring import mark_safe
admin.site.site_header='Burger House'
admin.site.site_title='BurgerHouse'
admin.site.index_title='Admin Sahifasi'
admin.site.login_template='admin/login.html'

class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1
    # readonly_fields =('image',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','price','preparation_time','category','get_image')
    list_editable = ('category',)
    list_filter = ('category',)
    list_display_links = ('name',)
    search_fields = ('name','description','category__name')
    inlines = [
        ProductImageInline,
    ]

    def get_image(self,obj):
        images=ProductImage.objects.filter(product=obj)
        if images:
            product_image=images[0]
            return str(mark_safe(f'<img src="{product_image.image.url}>'))
        else:
            return '-'


admin.site.register([Category,Additional,Comment])



