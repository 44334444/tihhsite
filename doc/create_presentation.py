#!/usr/bin/env python3
"""Создание презентации проекта Тихорецк в формате .odt"""

import os
import zipfile
from datetime import datetime

def create_odt():
    """Создание ODT файла вручную через XML"""
    
    doc_dir = "D:/proj/tichorecksite/doc"
    os.makedirs(doc_dir, exist_ok=True)
    
    # content.xml - основное содержимое документа
    content_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-content
    xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
    xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
    xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
    xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"
    xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"
    xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    office:version="1.3">
    
    <office:automatic-styles>
        <!-- Стили -->
        <style:style style:name="Title" style:family="paragraph">
            <style:text-properties fo:font-size="24pt" fo:font-weight="bold" fo:color="#2C6FB7"/>
        </style:style>
        <style:style style:name="Subtitle" style:family="paragraph">
            <style:text-properties fo:font-size="14pt" fo:color="#666666"/>
        </style:style>
        <style:style style:name="Section" style:family="paragraph">
            <style:text-properties fo:font-size="18pt" fo:font-weight="bold" fo:color="#7CB9E8"/>
        </style:style>
        <style:style style:name="Body" style:family="paragraph">
            <style:text-properties fo:font-size="11pt" fo:font-family="Arial"/>
        </style:style>
        <style:style style:name="Caption" style:family="paragraph">
            <style:text-properties fo:font-size="10pt" fo:font-style="italic" fo:color="#555555"/>
        </style:style>
        <style:style style:name="Bullet" style:family="paragraph" style:parent-style-name="List_20_Content">
            <style:text-properties fo:font-size="11pt"/>
        </style:style>
    </office:automatic-styles>
    
    <office:body>
        <office:text>
            <!-- Заголовок -->
            <text:p text:style-name="Title">Презентация проекта</text:p>
            <text:p text:style-name="Title">Тихорецк: Цифровая летопись города</text:p>
            <text:p text:style-name="Subtitle">Индивидуальный проект по информатике</text:p>
            <text:p text:style-name="Caption">2025-2026 учебный год</text:p>
            
            <!-- Разделитель -->
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Описание проекта -->
            <text:p text:style-name="Section">О проекте</text:p>
            <text:p text:style-name="Body">
                «Тихорецк: Цифровая летопись города» — это интерактивный веб-сайт, 
                посвящённый истории города Тихорецк Краснодарского края. 
                Проект охватывает период с 1874 года (открытие железнодорожной станции) 
                до наших дней (2025-2026).
            </text:p>
            <text:p text:style-name="Body"/>
            
            <text:p text:style-name="Body">Цели проекта:</text:p>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">Сохранение и популяризация истории города</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Создание доступного цифрового ресурса</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Демонстрация навыков веб-разработки</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 1: Главная страница -->
            <text:p text:style-name="Section">1. Главная страница (index.html)</text:p>
            <text:p text:style-name="Body">
                Главная страница сайта содержит «героический» блок с названием проекта 
                и призывом начать путешествие по истории города. Навигационное меню 
                обеспечивает быстрый доступ ко всем разделам.
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">Особенности:</text:p>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">Адаптивный дизайн для мобильных устройств</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Переключение темы (тёмная/светлая)</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Плавная анимация при скролле</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Мобильное меню-бургер</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Caption">
                [Место для скриншота: Главная страница сайта - http://localhost:8080]
            </text:p>
            <text:p text:style-name="Caption">
                Скриншот: Главный экран с навигацией и описанием проекта
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 2: История -->
            <text:p text:style-name="Section">2. История города</text:p>
            <text:p text:style-name="Body">
                Раздел содержит подробную историю Тихорецка с 1874 года до наших дней. 
                Включает ключевые события: рождение станции, революцию 1905 года, 
                Великую Отечественную войну, послевоенное восстановление, цифровизацию 
                и современное развитие.
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">Страницы истории:</text:p>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">history.html — подробная хронология событий</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">about.html — география, экономика, факты</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Интерактивные карточки с раскрывающимися деталями</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Caption">
                [Место для скриншота: Раздел «История города» - http://localhost:8080/history.html]
            </text:p>
            <text:p text:style-name="Caption">
                Скриншот: Хронологическая лента с ключевыми событиями
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 3: Галерея -->
            <text:p text:style-name="Section">3. Галерея фотографий</text:p>
            <text:p text:style-name="Body">
                Галерея содержит 10 фотографий города: железнодорожный вокзал, 
                центральная площадь, Свято-Успенский храм, городской парк, 
                памятник защитникам города, Клуб Меньшикова, завод «Красный молот» 
                и другие достопримечательности.
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">Функционал галереи:</text:p>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">Lightbox для просмотра фото в полном размере</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Навигация стрелками и клавиатурой</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Фильтрация по категориям</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Адаптивная сетка</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Caption">
                [Место для скриншота: Галерея - http://localhost:8080/gallery.html]
            </text:p>
            <text:p text:style-name="Caption">
                Скриншот: Сетка фотографий с подписями
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 4: Технологии -->
            <text:p text:style-name="Section">4. Технологии</text:p>
            <text:p text:style-name="Body">Проект создан с использованием современных технологий:</text:p>
            <text:p text:style-name="Body"/>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">HTML5 — семантическая разметка</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">CSS3 — стили, анимации, адаптивный дизайн</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">TypeScript — типизированный JavaScript для надёжности</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">IntersectionObserver API — анимации при скролле</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Font Awesome — иконки</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Google Fonts — шрифты Inter и Playfair Display</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 5: Функционал -->
            <text:p text:style-name="Section">5. Ключевой функционал</text:p>
            <text:list>
                <text:list-item>
                    <text:p text:style-name="Bullet">Тёмная и светлая тема с сохранением в localStorage</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Адаптивная навигация с мобильным меню</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Интерактивная хронология с раскрывающимися деталями</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Слайдер галереи на главной странице</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Плавный скролл к разделам</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Lazy loading для изображений</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">SEO оптимизация (Open Graph, мета-теги)</text:p>
                </text:list-item>
                <text:list-item>
                    <text:p text:style-name="Bullet">Доступность (ARIA атрибуты)</text:p>
                </text:list-item>
            </text:list>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 6: Структура -->
            <text:p text:style-name="Section">6. Структура проекта</text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">Файлы проекта:</text:p>
            <text:p text:style-name="Body">  • index.html — главная страница</text:p>
            <text:p text:style-name="Body">  • history.html — подробная история</text:p>
            <text:p text:style-name="Body">  • about.html — география и экономика</text:p>
            <text:p text:style-name="Body">  • gallery.html — галерея фотографий</text:p>
            <text:p text:style-name="Body">  • app.ts — основной код на TypeScript</text:p>
            <text:p text:style-name="Body">  • app.js — скомпилированный JavaScript</text:p>
            <text:p text:style-name="Body">  • style.css — стили сайта</text:p>
            <text:p text:style-name="Body">  • images/ — фотографии города</text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Раздел 7: Развёртывание -->
            <text:p text:style-name="Section">7. Развёртывание</text:p>
            <text:p text:style-name="Body">
                Сайт размещён на GitHub Pages по адресу:
            </text:p>
            <text:p text:style-name="Body">  https://cawa8.github.io/tichorecksite/</text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">
                Автоматическое развёртывание настроено через GitHub Actions workflow.
            </text:p>
            <text:p text:style-name="Body"/>
            <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
            <text:p text:style-name="Body"/>
            
            <!-- Заключение -->
            <text:p text:style-name="Section">Заключение</text:p>
            <text:p text:style-name="Body">
                Проект «Тихорецк: Цифровая летопись города» демонстрирует навыки 
                веб-разработки, работы с TypeScript, адаптивного дизайна и создания 
                интерактивных элементов. Сайт готов к использованию и может быть 
                дополнен новыми материалами о городе.
            </text:p>
            
        </office:text>
    </office:body>
</office:document-content>'''
    
    # meta.xml - метаданные
    meta_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-meta
    xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
    xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0"
    office:version="1.3">
    <office:meta>
        <meta:creation-date>2026-04-12T20:00:00</meta:creation-date>
        <meta:generator>Python ODT Generator</meta:generator>
        <meta:document-statistic meta:paragraph-count="50" meta:word-count="800"/>
    </office:meta>
</office:document-meta>'''
    
    # mimetype
    mimetype = 'application/vnd.oasis.opendocument.text'
    
    # manifest.xml
    manifest_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.3">
    <manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/>
    <manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>
    <manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>
    <manifest:file-entry manifest:full-path="mimetype" manifest:media-type=""/>
</manifest:manifest>'''
    
    # Создаём ODT файл
    output_file = os.path.join(doc_dir, 'Презентация_Тихорецк.odt')
    
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('mimetype', mimetype, compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/manifest.xml', manifest_xml)
        z.writestr('meta.xml', meta_xml)
        z.writestr('content.xml', content_xml.encode('utf-8'))
    
    size = os.path.getsize(output_file) // 1024
    print(f'✓ Презентация создана: {output_file}')
    print(f'  Размер: {size} KB')
    print(f'')
    print('Инструкция:')
    print('1. Откройте сайт локально: http://localhost:8080')
    print('2. Сделайте скриншоты разделов')
    print('3. Откройте Презентация_Тихорецк.odt в LibreOffice')
    print('4. Вставьте скриншоты в отмеченные места')
    print('5. Сохраните документ')

if __name__ == '__main__':
    create_odt()
