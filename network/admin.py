from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import NetworkNode, Product


@admin.action(description='Очистить задолженность перед поставщиком')
def clear_debt_action(modeladmin, request, queryset):
    queryset.update(debt=0.00)


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'supplier_link', 'debt', 'created_at', 'level')
    list_filter = ('city',)
    actions = [clear_debt_action]

    def supplier_link(self, obj):
        if obj.supplier:
            # Создаем кликабельную ссылку на страницу поставщика в админке
            link = reverse("admin:network_networknode_change", args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', link, obj.supplier.name)
        return "-"

    supplier_link.short_description = 'Поставщик'


admin.site.register(Product)
