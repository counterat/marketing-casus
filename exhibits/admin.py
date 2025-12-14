from django.contrib import admin
from django import forms
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import ExhibitSection, Exhibit, UserExhibit, ExhibitImage


class ExhibitImageInline(admin.TabularInline):
    """Inline для загрузки изображений экспонатов"""
    model = ExhibitImage
    extra = 1
    fields = ('image', 'image_preview', 'uploaded_at')
    readonly_fields = ('image_preview', 'uploaded_at')
    
    def image_preview(self, obj):
        """Показывает превью изображения"""
        if obj and obj.image:
            return format_html(
                '<img src="{}" style="max-width: 100px; max-height: 100px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url
            )
        return mark_safe('<span style="color: #999;">Нет изображения</span>')
    image_preview.short_description = 'Превью'


class ExhibitSectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'description_preview', 'exhibits_count')
    search_fields = ('name', 'description')
    list_per_page = 20
    
    def description_preview(self, obj):
        """Показывает краткое описание секции"""
        if obj.description:
            return obj.description[:100] + '...' if len(obj.description) > 100 else obj.description
        return '-'
    description_preview.short_description = 'Описание'
    
    def exhibits_count(self, obj):
        """Показывает количество экспонатов в секции"""
        count = obj.exhibit_set.count()
        return format_html('<strong>{}</strong> экспонатов', count)
    exhibits_count.short_description = 'Количество экспонатов'


class ExhibitAdminForm(forms.ModelForm):
    """Форма для удобного редактирования image_urls"""
    image_urls_text = forms.CharField(
        label='URL изображений (по одному на строку)',
        widget=forms.Textarea(attrs={
            'rows': 5,
            'placeholder': 'Введите URL изображений, по одному на строку:\nhttps://example.com/image1.jpg\nhttps://example.com/image2.jpg'
        }),
        required=False,
        help_text='Введите URL изображений, каждый с новой строки'
    )
    
    class Meta:
        model = Exhibit
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Загружаем существующие URL в текстовое поле
            if self.instance.image_urls:
                self.fields['image_urls_text'].initial = '\n'.join(self.instance.image_urls)
        else:
            self.fields['image_urls_text'].initial = ''
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        # Преобразуем текст в список URL
        text = self.cleaned_data.get('image_urls_text', '')
        if text:
            urls = [url.strip() for url in text.split('\n') if url.strip()]
            instance.image_urls = urls
        else:
            instance.image_urls = []
        
        if commit:
            instance.save()
        return instance


@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    form = ExhibitAdminForm
    inlines = [ExhibitImageInline]
    list_display = ('title', 'section', 'qr_code_id_short', 'image_preview', 'images_count')
    list_filter = ('section',)
    search_fields = ('title', 'description', 'qr_code_id')
    list_per_page = 25
    readonly_fields = ('qr_code_id', 'image_preview_large')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'section', 'description')
        }),
        ('QR код', {
            'fields': ('qr_code_id',),
            'description': 'QR код генерируется автоматически при создании экспоната'
        }),
        ('Изображения', {
            'fields': ('image_urls_text', 'image_preview_large'),
            'description': 'Загрузите изображения ниже или добавьте URL изображений, по одному на строку'
        }),
    )
    
    def qr_code_id_short(self, obj):
        """Показывает короткую версию QR кода"""
        if obj.qr_code_id:
            return format_html('<code>{}</code>', obj.qr_code_id[:20] + '...')
        return '-'
    qr_code_id_short.short_description = 'QR код'
    
    def image_preview(self, obj):
        """Показывает превью первого изображения в списке"""
        if obj.image_urls and len(obj.image_urls) > 0:
            return format_html(
                '<img src="{}" style="max-width: 80px; max-height: 60px; object-fit: cover; border-radius: 4px;" />',
                obj.image_urls[0]
            )
        return mark_safe('<span style="color: #999;">Нет изображений</span>')
    image_preview.short_description = 'Превью'
    
    def image_preview_large(self, obj):
        """Показывает все изображения в большем размере"""
        if obj.image_urls and len(obj.image_urls) > 0:
            images_html = ''
            for i, url in enumerate(obj.image_urls[:5]):  # Показываем максимум 5
                images_html += format_html(
                    '<div style="margin-bottom: 10px;">'
                    '<img src="{}" style="max-width: 300px; max-height: 200px; object-fit: cover; border-radius: 4px; border: 1px solid #ddd;" />'
                    '<br><small>{}</small>'
                    '</div>',
                    url, url
                )
            if len(obj.image_urls) > 5:
                images_html += format_html('<p><small>... и еще {} изображений</small></p>', len(obj.image_urls) - 5)
            return format_html('<div>{}</div>', images_html)
        return mark_safe('<p style="color: #999;">Нет изображений</p>')
    image_preview_large.short_description = 'Предпросмотр изображений'
    
    def images_count(self, obj):
        """Показывает количество изображений"""
        count = len(obj.image_urls) if obj.image_urls else 0
        if count > 0:
            return format_html('<strong>{}</strong> изображений', count)
        return mark_safe('<span style="color: #999;">0</span>')
    images_count.short_description = 'Изображения'


@admin.register(UserExhibit)
class UserExhibitAdmin(admin.ModelAdmin):
    list_display = ('profile', 'exhibit', 'exhibit_section')
    list_filter = ('exhibit__section',)
    search_fields = ('profile__name', 'exhibit__title', 'exhibit__qr_code_id')
    list_per_page = 50
    
    def exhibit_section(self, obj):
        """Показывает секцию экспоната"""
        return obj.exhibit.section.name
    exhibit_section.short_description = 'Секция'


# Регистрируем секции экспонатов
admin.site.register(ExhibitSection, ExhibitSectionAdmin)


@admin.register(ExhibitImage)
class ExhibitImageAdmin(admin.ModelAdmin):
    """Админка для управления изображениями экспонатов"""
    list_display = ('exhibit', 'image_preview', 'uploaded_at')
    list_filter = ('uploaded_at', 'exhibit__section')
    search_fields = ('exhibit__title',)
    readonly_fields = ('image_preview', 'uploaded_at')
    list_per_page = 30
    
    fieldsets = (
        ('Информация', {
            'fields': ('exhibit', 'image', 'image_preview', 'uploaded_at')
        }),
    )
    
    def image_preview(self, obj):
        """Показывает превью изображения"""
        if obj and obj.image:
            return format_html(
                '<img src="{}" style="max-width: 300px; max-height: 300px; object-fit: cover; border-radius: 4px; border: 1px solid #ddd;" />',
                obj.image.url
            )
        return mark_safe('<span style="color: #999;">Нет изображения</span>')
    image_preview.short_description = 'Превью'
