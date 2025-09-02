from django.contrib import admin
from .models import Category,News,Comment,Subscription


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name','slug']
    list_per_page = 10

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['short_title', 'ctg']  # 'title' o‘rniga 'short_title' ishlatamiz
    readonly_fields = ['view', 'tag', 'date']

    @admin.display(empty_value="???")

    def short_title(self, obj):  # Metod nomini 'short_title' ga o‘zgartiramiz
        # print("shu yerga keldi")  # Bu ishlayotganligini tekshirish uchun
        return f"{' '.join(obj.title.split()[:2])}"  # Birinchi ikkita so‘zni qaytaradi


admin.site.register(Comment)
admin.site.register(Subscription)