from profiles.models import Profile
from django.db import models
from django.core.files.storage import default_storage
import uuid
import os


def generate_qr_code():
    return str(uuid.uuid4())


def exhibit_image_upload_path(instance, filename):
    """Generates path for uploading exhibit images"""
    # Create path: media/exhibits/exhibit_<id>/<filename>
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
        verbose_name = 'Exhibit Section'
        verbose_name_plural = 'Exhibit Sections'


class Exhibit(models.Model):
    title = models.CharField(max_length=255)
    section = models.ForeignKey(ExhibitSection, on_delete=models.CASCADE)
    description = models.TextField()
    qr_code_id = models.CharField(max_length=255, default=generate_qr_code, unique=True)
    image_urls = models.JSONField(default=list)
    
    def __str__(self):
        return f"{self.title} ({self.section.name})"
    
    class Meta:
        verbose_name = 'Exhibit'
        verbose_name_plural = 'Exhibits'
        ordering = ['section', 'title']


class ExhibitImage(models.Model):
    """Model for storing uploaded exhibit images"""
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE, related_name='uploaded_images')
    image = models.ImageField(upload_to=exhibit_image_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Image for {self.exhibit.title}"
    
    def get_url(self):
        """Returns image URL"""
        if self.image:
            return self.image.url
        return None
    
    def save(self, *args, **kwargs):
        """Override save to automatically add URL to image_urls"""
        super().save(*args, **kwargs)
        # Add URL to exhibit's image_urls
        if self.exhibit:
            if not self.exhibit.image_urls:
                self.exhibit.image_urls = []
            url = self.get_url()
            if url and url not in self.exhibit.image_urls:
                self.exhibit.image_urls.append(url)
                self.exhibit.save(update_fields=['image_urls'])
    
    def delete(self, *args, **kwargs):
        """Override delete to remove URL from image_urls"""
        url = self.get_url()
        if self.exhibit and url and self.exhibit.image_urls:
            if url in self.exhibit.image_urls:
                self.exhibit.image_urls.remove(url)
                self.exhibit.save(update_fields=['image_urls'])
        # Delete file
        if self.image:
            self.image.delete(save=False)
        super().delete(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Exhibit Image'
        verbose_name_plural = 'Exhibit Images'
        ordering = ['-uploaded_at']


class UserExhibit(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.profile.name} - {self.exhibit.title}"
    
    class Meta:
        unique_together = ("profile", "exhibit")
        verbose_name = 'Favorite Exhibit'
        verbose_name_plural = 'Favorite Exhibits' 