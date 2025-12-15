from django.contrib import admin
from django import forms
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import ExhibitSection, Exhibit, UserExhibit, ExhibitImage


class ExhibitImageInline(admin.TabularInline):
    """Inline for uploading exhibit images"""
    model = ExhibitImage
    extra = 1
    fields = ('image', 'image_preview', 'uploaded_at')
    readonly_fields = ('image_preview', 'uploaded_at')
    
    def image_preview(self, obj):
        """Shows image preview"""
        if obj and obj.image:
            return format_html(
                '<img src="{}" style="max-width: 100px; max-height: 100px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url
            )
        return mark_safe('<span style="color: #999;">No image</span>')
    image_preview.short_description = 'Preview'


class ExhibitSectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'description_preview', 'exhibits_count')
    search_fields = ('name', 'description')
    list_per_page = 20
    
    def description_preview(self, obj):
        """Shows brief section description"""
        if obj.description:
            return obj.description[:100] + '...' if len(obj.description) > 100 else obj.description
        return '-'
    description_preview.short_description = 'Description'
    
    def exhibits_count(self, obj):
        """Shows number of exhibits in section"""
        count = obj.exhibit_set.count()
        return format_html('<strong>{}</strong> exhibits', count)
    exhibits_count.short_description = 'Exhibits Count'


class ExhibitAdminForm(forms.ModelForm):
    """Form for convenient editing of image_urls"""
    image_urls_text = forms.CharField(
        label='Image URLs (one per line)',
        widget=forms.Textarea(attrs={
            'rows': 5,
            'placeholder': 'Enter image URLs, one per line:\nhttps://example.com/image1.jpg\nhttps://example.com/image2.jpg'
        }),
        required=False,
        help_text='Enter image URLs, each on a new line'
    )
    
    class Meta:
        model = Exhibit
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Load existing URLs into text field
            if self.instance.image_urls:
                self.fields['image_urls_text'].initial = '\n'.join(self.instance.image_urls)
        else:
            self.fields['image_urls_text'].initial = ''
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        # Convert text to URL list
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
        ('Basic Information', {
            'fields': ('title', 'section', 'description')
        }),
        ('QR Code', {
            'fields': ('qr_code_id',),
            'description': 'QR code is automatically generated when creating an exhibit'
        }),
        ('Images', {
            'fields': ('image_urls_text', 'image_preview_large'),
            'description': 'Upload images below or add image URLs, one per line'
        }),
    )
    
    def qr_code_id_short(self, obj):
        """Shows short version of QR code"""
        if obj.qr_code_id:
            return format_html('<code>{}</code>', obj.qr_code_id[:20] + '...')
        return '-'
    qr_code_id_short.short_description = 'QR Code'
    
    def image_preview(self, obj):
        """Shows preview of first image in list"""
        if obj.image_urls and len(obj.image_urls) > 0:
            return format_html(
                '<img src="{}" style="max-width: 80px; max-height: 60px; object-fit: cover; border-radius: 4px;" />',
                obj.image_urls[0]
            )
        return mark_safe('<span style="color: #999;">No images</span>')
    image_preview.short_description = 'Preview'
    
    def image_preview_large(self, obj):
        """Shows all images in larger size"""
        if obj.image_urls and len(obj.image_urls) > 0:
            images_html = ''
            for i, url in enumerate(obj.image_urls[:5]):  # Show maximum 5
                images_html += format_html(
                    '<div style="margin-bottom: 10px;">'
                    '<img src="{}" style="max-width: 300px; max-height: 200px; object-fit: cover; border-radius: 4px; border: 1px solid #ddd;" />'
                    '<br><small>{}</small>'
                    '</div>',
                    url, url
                )
            if len(obj.image_urls) > 5:
                images_html += format_html('<p><small>... and {} more images</small></p>', len(obj.image_urls) - 5)
            return format_html('<div>{}</div>', images_html)
        return mark_safe('<p style="color: #999;">No images</p>')
    image_preview_large.short_description = 'Image Preview'
    
    def images_count(self, obj):
        """Shows number of images"""
        count = len(obj.image_urls) if obj.image_urls else 0
        if count > 0:
            return format_html('<strong>{}</strong> images', count)
        return mark_safe('<span style="color: #999;">0</span>')
    images_count.short_description = 'Images'


@admin.register(UserExhibit)
class UserExhibitAdmin(admin.ModelAdmin):
    list_display = ('profile', 'exhibit', 'exhibit_section')
    list_filter = ('exhibit__section',)
    search_fields = ('profile__name', 'exhibit__title', 'exhibit__qr_code_id')
    list_per_page = 50
    
    def exhibit_section(self, obj):
        """Shows exhibit section"""
        return obj.exhibit.section.name
    exhibit_section.short_description = 'Section'


# Register exhibit sections
admin.site.register(ExhibitSection, ExhibitSectionAdmin)


@admin.register(ExhibitImage)
class ExhibitImageAdmin(admin.ModelAdmin):
    """Admin for managing exhibit images"""
    list_display = ('exhibit', 'image_preview', 'uploaded_at')
    list_filter = ('uploaded_at', 'exhibit__section')
    search_fields = ('exhibit__title',)
    readonly_fields = ('image_preview', 'uploaded_at')
    list_per_page = 30
    
    fieldsets = (
        ('Information', {
            'fields': ('exhibit', 'image', 'image_preview', 'uploaded_at')
        }),
    )
    
    def image_preview(self, obj):
        """Shows image preview"""
        if obj and obj.image:
            return format_html(
                '<img src="{}" style="max-width: 300px; max-height: 300px; object-fit: cover; border-radius: 4px; border: 1px solid #ddd;" />',
                obj.image.url
            )
        return mark_safe('<span style="color: #999;">No image</span>')
    image_preview.short_description = 'Preview'
