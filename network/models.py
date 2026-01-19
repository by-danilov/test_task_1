from django.db import models


class NetworkNode(models.Model):
    # Тип звена для удобства отображения, хотя уровень высчитывается динамически
    class NodeType(models.IntegerChoices):
        FACTORY = 0, 'Завод'
        RETAIL = 1, 'Розничная сеть'
        ENTREPRENEUR = 2, 'Индивидуальный предприниматель'

    name = models.CharField(max_length=255, verbose_name="Название")

    # Контакты
    email = models.EmailField(verbose_name="Email")
    country = models.CharField(max_length=100, verbose_name="Страна")
    city = models.CharField(max_length=100, verbose_name="Город")
    street = models.CharField(max_length=100, verbose_name="Улица")
    house_number = models.CharField(max_length=20, verbose_name="Номер дома")

    # Поставщик и задолженность
    supplier = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Поставщик"
    )
    debt = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=0.00,
        verbose_name="Задолженность перед поставщиком"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")

    @property
    def level(self):
        """Динамическое определение уровня иерархии."""
        level = 0
        current = self.supplier
        while current:
            level += 1
            current = current.supplier
        return level

    def __str__(self):
        return f"{self.name} (Уровень {self.level})"

    class Meta:
        verbose_name = "Звено сети"
        verbose_name_plural = "Звенья сети"


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название товара")
    model = models.CharField(max_length=255, verbose_name="Модель")
    release_date = models.DateField(verbose_name="Дата выхода на рынок")
    node = models.ForeignKey(
        NetworkNode,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name="Владелец"
    )

    def __str__(self):
        return self.name
