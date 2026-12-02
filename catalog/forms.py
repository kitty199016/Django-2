from django import forms
from catalog.models import Product

# Список запрещенных слов из Задания 1
FORBIDDEN_WORDS = [
    'казино', 'криптовалюта', 'крипта', 'биржа',
    'дешево', 'бесплатно', 'обман', 'полиция', 'радар'
]


class StyleFormMixin:
    """Миксин для стилизации форм (Задание 3)"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            # Для чекбоксов в Bootstrap используется отдельный класс
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'


class ProductForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Product
        # Исключаем поля дат, так как они обычно заполняются автоматически
        exclude = ('created_at', 'updated_at')

    def clean_name(self):
        name = self.cleaned_data['name']
        for word in FORBIDDEN_WORDS:
            if word in name.lower():
                raise forms.ValidationError(f'Название не должно содержать запрещенное слово: "{word}"')
        return name

    def clean_description(self):
        description = self.cleaned_data['description']
        for word in FORBIDDEN_WORDS:
            if word in description.lower():
                raise forms.ValidationError(f'Описание не должно содержать запрещенное слово: "{word}"')
        return description

    def clean_price(self):
        """Валидация цены (Задание 2)"""
        price = self.cleaned_data['price']
        if price < 0:
            raise forms.ValidationError('Цена продукта не может быть отрицательной.')
        return price
