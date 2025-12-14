from django.contrib import admin
from .models import Profile, ProfileToken


class ProfileTokenInline(admin.StackedInline):
    model = ProfileToken
    can_delete = False
    readonly_fields = ('token',)
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'field_of_work', 'age', 'city', 'favorites_count', 'created_at')
    list_filter = ('field_of_work', 'city', 'created_at')
    search_fields = ('name', 'field_of_work', 'city')
    list_per_page = 30
    readonly_fields = ('created_at', 'updated_at')
    inlines = [ProfileTokenInline]
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'field_of_work', 'age', 'city')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def favorites_count(self, obj):
        """Показывает количество избранных экспонатов"""
        count = obj.userexhibit_set.count()
        return count
    favorites_count.short_description = 'Избранных экспонатов'


@admin.register(ProfileToken)
class ProfileTokenAdmin(admin.ModelAdmin):
    list_display = ('profile', 'token_short')
    search_fields = ('profile__name', 'token')
    readonly_fields = ('token',)
    list_per_page = 50
    
    def token_short(self, obj):
        """Показывает короткую версию токена"""
        if obj.token:
            return f"{obj.token[:16]}..."
        return '-'
    token_short.short_description = 'Токен'
