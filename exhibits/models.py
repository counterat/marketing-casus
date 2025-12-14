from profiles.models import Profile
from django.db import models
from django.core.files.storage import default_storage
import uuid
import os


def generate_qr_code():
    return str(uuid.uuid4())


def exhibit_image_upload_path(instance, filename):
    """Генерирует путь для загрузки изображений экспонатов"""
    # Создаем путь: media/exhibits/exhibit_<id>/<filename>
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('exhibits', f'exhibit_{instance.exhibit.id}', filename)


# Create your models here.
class ExhibitSection(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Секция экспонатов'
        verbose_name_plural = 'Секции экспонатов'


class Exhibit(models.Model):
    title = models.CharField(max_length=255)
    section = models.ForeignKey(ExhibitSection, on_delete=models.CASCADE)
    description = models.TextField()
    qr_code_id = models.CharField(max_length=255, default=generate_qr_code, unique=True)
    image_urls = models.JSONField(default=list)
    
    def __str__(self):
        return f"{self.title} ({self.section.name})"
    
    class Meta:
        verbose_name = 'Экспонат'
        verbose_name_plural = 'Экспонаты'
        ordering = ['section', 'title']


class ExhibitImage(models.Model):
    """Модель для хранения загруженных изображений экспонатов"""
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE, related_name='uploaded_images')
    image = models.ImageField(upload_to=exhibit_image_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Изображение для {self.exhibit.title}"
    
    def get_url(self):
        """Возвращает URL изображения"""
        if self.image:
            return self.image.url
        return None
    
    def save(self, *args, **kwargs):
        """Переопределяем save для автоматического добавления URL в image_urls"""
        super().save(*args, **kwargs)
        # Добавляем URL в image_urls экспоната
        if self.exhibit:
            if not self.exhibit.image_urls:
                self.exhibit.image_urls = []
            url = self.get_url()
            if url and url not in self.exhibit.image_urls:
                self.exhibit.image_urls.append(url)
                self.exhibit.save(update_fields=['image_urls'])
    
    def delete(self, *args, **kwargs):
        """Переопределяем delete для удаления URL из image_urls"""
        url = self.get_url()
        if self.exhibit and url and self.exhibit.image_urls:
            if url in self.exhibit.image_urls:
                self.exhibit.image_urls.remove(url)
                self.exhibit.save(update_fields=['image_urls'])
        # Удаляем файл
        if self.image:
            self.image.delete(save=False)
        super().delete(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Изображение экспоната'
        verbose_name_plural = 'Изображения экспонатов'
        ordering = ['-uploaded_at']


class UserExhibit(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.profile.name} - {self.exhibit.title}"
    
    class Meta:
        unique_together = ("profile", "exhibit")
        verbose_name = 'Избранный экспонат'
        verbose_name_plural = 'Избранные экспонаты' 