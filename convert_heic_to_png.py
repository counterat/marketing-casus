#!/usr/bin/env python3
"""
Скрипт для конвертации HEIC изображений в PNG
Использует pillow-heif для работы с HEIC форматом
"""
import os
from pathlib import Path
from PIL import Image
import pillow_heif

# Регистрируем HEIF opener
pillow_heif.register_heif_opener()


def convert_heic_to_png(input_path, output_path=None, quality=95):
    """
    Конвертирует HEIC файл в PNG
    
    Args:
        input_path: Путь к исходному HEIC файлу
        output_path: Путь для сохранения PNG (если None, создается автоматически)
        quality: Качество PNG (1-100, по умолчанию 95)
    
    Returns:
        Путь к созданному PNG файлу или None в случае ошибки
    """
    try:
        # Открываем HEIC файл
        img = Image.open(input_path)
        
        # Если output_path не указан, создаем его на основе input_path
        if output_path is None:
            output_path = str(input_path).rsplit('.', 1)[0] + '.png'
        
        # Конвертируем в RGB если нужно (HEIC может быть в других цветовых пространствах)
        if img.mode in ('RGBA', 'LA', 'P'):
            # Создаем белый фон для прозрачных изображений
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Сохраняем как PNG
        img.save(output_path, 'PNG', optimize=True)
        return output_path
    except Exception as e:
        print(f"Ошибка при конвертации {input_path}: {e}")
        return None


def convert_directory(docs_dir='docs', delete_original=False):
    """
    Конвертирует все HEIC файлы в папке docs и подпапках
    
    Args:
        docs_dir: Путь к папке docs
        delete_original: Удалять ли оригинальные HEIC файлы после конвертации
    """
    docs_path = Path(docs_dir)
    
    if not docs_path.exists():
        print(f"Папка {docs_dir} не найдена!")
        return
    
    # Находим все HEIC файлы
    heic_files = list(docs_path.rglob('*.HEIC')) + list(docs_path.rglob('*.heic'))
    
    if not heic_files:
        print("HEIC файлы не найдены!")
        return
    
    print(f"Найдено {len(heic_files)} HEIC файлов для конвертации...")
    print("-" * 60)
    
    converted = 0
    failed = 0
    
    for heic_file in heic_files:
        png_file = heic_file.with_suffix('.png')
        
        # Пропускаем если PNG уже существует
        if png_file.exists():
            print(f"⏭  Пропущен (PNG уже существует): {heic_file.relative_to(docs_path)}")
            continue
        
        print(f"🔄 Конвертирую: {heic_file.relative_to(docs_path)}")
        
        result = convert_heic_to_png(heic_file, png_file)
        
        if result:
            converted += 1
            print(f"✅ Создан: {png_file.relative_to(docs_path)}")
            
            # Удаляем оригинальный файл если нужно
            if delete_original:
                heic_file.unlink()
                print(f"🗑  Удален оригинал: {heic_file.relative_to(docs_path)}")
        else:
            failed += 1
            print(f"❌ Ошибка при конвертации: {heic_file.relative_to(docs_path)}")
    
    print("-" * 60)
    print(f"Готово! Конвертировано: {converted}, Ошибок: {failed}")


if __name__ == '__main__':
    import sys
    
    # Проверяем аргументы командной строки
    delete_original = '--delete' in sys.argv or '-d' in sys.argv
    
    if delete_original:
        response = input("⚠️  Вы уверены, что хотите удалить оригинальные HEIC файлы? (yes/no): ")
        if response.lower() not in ('yes', 'y', 'да', 'д'):
            print("Отменено. Оригинальные файлы сохранены.")
            delete_original = False
    
    convert_directory(delete_original=delete_original)

