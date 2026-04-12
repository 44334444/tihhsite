#!/usr/bin/env python3
"""Создание презентации проекта Тихорецк в формате .odp (LibreOffice Impress)"""

import os
import zipfile
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom

def prettify(elem):
    """Возвращает красивый XML"""
    rough = tostring(elem, encoding='unicode')
    parsed = minidom.parseString(rough)
    return parsed.toprettyxml(indent='  ', encoding='UTF-8')

def create_odp():
    """Создание ODP файла"""
    
    doc_dir = "D:/proj/tichorecksite/doc"
    os.makedirs(doc_dir, exist_ok=True)
    
    # mimetype (должен быть первым и без сжатия)
    mimetype = 'application/vnd.oasis.opendocument.presentation'
    
    # manifest.xml
    manifest_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.3">
  <manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.presentation"/>
  <manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>
  <manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>
  <manifest:file-entry manifest:full-path="styles.xml" manifest:media-type="text/xml"/>
  <manifest:file-entry manifest:full-path="settings.xml" manifest:media-type="text/xml"/>
  <manifest:file-entry manifest:full-path="META-INF/manifest.xml" manifest:media-type=""/>
</manifest:manifest>'''.encode('utf-8')
    
    # meta.xml
    meta_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-meta xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0" office:version="1.3">
  <office:meta>
    <meta:generator>Python ODP Generator</meta:generator>
    <meta:creation-date>2026-04-12T20:00:00</meta:creation-date>
    <meta:initial-creator>Tikhoretsk Project</meta:initial-creator>
    <meta:editing-duration>PT30M</meta:editing-duration>
  </office:meta>
</office:document-meta>'''.encode('utf-8')
    
    # styles.xml
    styles_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-styles xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" office:version="1.3">
  <office:styles>
    <style:default-style style:family="graphic">
      <style:graphic-properties fo:fill-color="#7cb9e8"/>
    </style:default-style>
  </office:styles>
  <office:automatic-styles>
    <style:style style:name="title" style:family="paragraph">
      <style:text-properties fo:font-size="32pt" fo:font-weight="bold" fo:color="#2C6FB7"/>
    </style:style>
    <style:style style:name="subtitle" style:family="paragraph">
      <style:text-properties fo:font-size="20pt" fo:color="#555555"/>
    </style:style>
    <style:style style:name="body" style:family="paragraph">
      <style:text-properties fo:font-size="14pt"/>
    </style:style>
    <style:style style:name="slide-title" style:family="paragraph">
      <style:text-properties fo:font-size="24pt" fo:font-weight="bold" fo:color="#7CB9E8"/>
    </style:style>
    <style:style style:name="bullet" style:family="paragraph" style:parent-style-name="List">
      <style:text-properties fo:font-size="14pt"/>
    </style:style>
  </office:automatic-styles>
  <office:master-styles>
    <style:master-page style:name="Default" style:page-layout-name="pm1">
      <style:header/>
      <style:footer>
        <text:p xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" text:style-name="P1">Тихорецк: Цифровая летопись города</text:p>
      </style:footer>
    </style:master-page>
  </office:master-styles>
</office:document-styles>'''.encode('utf-8')
    
    # settings.xml
    settings_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-settings xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" office:version="1.3">
  <office:settings/>
</office:document-settings>'''.encode('utf-8')
    
    # content.xml - основное содержимое презентации
    content_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0" xmlns:presentation="urn:oasis:names:tc:opendocument:xmlns:presentation:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0" xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" xmlns:dr3d="urn:oasis:names:tc:opendocument:xmlns:dr3d:1.0" xmlns:chart="urn:oasis:names:tc:opendocument:xmlns:chart:1.0" xmlns:form="urn:oasis:names:tc:opendocument:xmlns:form:1.0" xmlns:number="urn:oasis:names:tc:opendocument:xmlns:datastyle:1.0" xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0" office:version="1.3">
  <office:body>
    <office:presentation>
      
      <!-- Слайд 1: Титульный -->
      <draw:page draw:name="Титульный слайд" draw:style-name="dp1" presentation:layout-name="Title Slide" draw:master-page-name="Default">
        <presentation:notes>
          <text:p text:style-name="Notes">Тихорецк: Цифровая летопись города - школьный проект по информатике 2025-2026</text:p>
        </presentation:notes>
        <text:p text:style-name="Title">Тихорецк: Цифровая летопись города</text:p>
        <text:p text:style-name="Subtitle">Индивидуальный проект по информатике</text:p>
        <text:p text:style-name="Subtitle">2025-2026 учебный год</text:p>
        <draw:frame draw:z-index="0" svg:width="1000" svg:height="2" draw:caption-point-ratio="1">
          <draw:fill-image/>
        </draw:frame>
        <text:p text:style-name="Subtitle">Интерактивный веб-сайт посвящённый истории города Тихорецк</text:p>
        <text:p text:style-name="Subtitle">от 1874 года до наших дней</text:p>
      </draw:page>
      
      <!-- Слайд 2: О проекте -->
      <draw:page draw:name="О проекте" draw:style-name="dp2" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">О проекте</text:p>
        <text:list>
          <text:list-item>
            <text:p>Интерактивный веб-сайт об истории города Тихорецк Краснодарского края</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Охватывает период с 1874 года (ж/д станция) до 2025-2026</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Содержит историю, галерею фотографий, интерактивную хронологию</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Размещён на GitHub Pages для свободного доступа</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">Цели проекта:</text:p>
        <text:list>
          <text:list-item>
            <text:p>Сохранение и популяризация истории города</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Создание доступного цифрового ресурса</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Демонстрация навыков веб-разработки</text:p>
          </text:list-item>
        </text:list>
      </draw:page>
      
      <!-- Слайд 3: Главная страница -->
      <draw:page draw:name="Главная страница" draw:style-name="dp3" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Главная страница</text:p>
        <text:p text:style-name="Body">Главный экран содержит:</text:p>
        <text:list>
          <text:list-item>
            <text:p>«Героический» блок с названием проекта</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Призыв начать путешествие по истории</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Навигационное меню</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">Особенности:</text:p>
        <text:list>
          <text:list-item>
            <text:p>Адаптивный дизайн для мобильных устройств</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Переключение темы (тёмная/светлая)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Плавная анимация при скролле</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Мобильное меню-бургер</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">[Скриншот: Главная страница сайта]</text:p>
      </draw:page>
      
      <!-- Слайд 4: История города -->
      <draw:page draw:name="История города" draw:style-name="dp4" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">История города</text:p>
        <text:p text:style-name="Body">Подробная хронология Тихорецка:</text:p>
        <text:list>
          <text:list-item>
            <text:p>1874 — Открытие ж/д станции Тихорецкая</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>1905 — Революционные события</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>1926 — Получение статуса города</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>1942-1943 — Великая Отечественная война</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>2020-2025 — Цифровая эпоха</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">Интерактивные карточки с раскрывающимися деталями</text:p>
        <text:p/>
        <text:p text:style-name="Body">[Скриншот: Раздел «История города»]</text:p>
      </draw:page>
      
      <!-- Слайд 5: Галерея -->
      <draw:page draw:name="Галерея" draw:style-name="dp5" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Галерея фотографий</text:p>
        <text:p text:style-name="Body">10 фотографий города:</text:p>
        <text:list>
          <text:list-item>
            <text:p>Железнодорожный вокзал (1886)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Центральная площадь</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Свято-Успенский храм (1910)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Городской парк</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Памятник защитникам города</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Клуб Меньшикова</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">Lightbox, навигация, адаптивная сетка</text:p>
        <text:p/>
        <text:p text:style-name="Body">[Скриншот: Галерея фотографий]</text:p>
      </draw:page>
      
      <!-- Слайд 6: Технологии -->
      <draw:page draw:name="Технологии" draw:style-name="dp6" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Технологии</text:p>
        <text:p text:style-name="Body">Проект создан с использованием:</text:p>
        <text:list>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">HTML5</text:span> — семантическая разметка</text:p>
          </text:list-item>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">CSS3</text:span> — стили, анимации, адаптивный дизайн</text:p>
          </text:list-item>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">TypeScript</text:span> — типизированный код</text:p>
          </text:list-item>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">IntersectionObserver</text:span> — анимации при скролле</text:p>
          </text:list-item>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">Font Awesome</text:span> — иконки</text:p>
          </text:list-item>
          <text:list-item>
            <text:p><text:span text:style-name="Strong">Google Fonts</text:span> — шрифты Inter, Playfair Display</text:p>
          </text:list-item>
        </text:list>
      </draw:page>
      
      <!-- Слайд 7: Функционал -->
      <draw:page draw:name="Функционал" draw:style-name="dp7" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Ключевой функционал</text:p>
        <text:list>
          <text:list-item>
            <text:p>Тёмная и светлая тема (localStorage)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Адаптивная навигация с мобильным меню</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Интерактивная хронология с деталями</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Слайдер галереи на главной</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Плавный скролл к разделам</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Lazy loading изображений</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>SEO оптимизация (Open Graph)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Доступность (ARIA атрибуты)</text:p>
          </text:list-item>
        </text:list>
      </draw:page>
      
      <!-- Слайд 8: Структура -->
      <draw:page draw:name="Структура" draw:style-name="dp8" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Структура проекта</text:p>
        <text:p text:style-name="Body">Файлы проекта:</text:p>
        <text:p text:style-name="Body">• index.html — главная страница</text:p>
        <text:p text:style-name="Body">• history.html — подробная история</text:p>
        <text:p text:style-name="Body">• about.html — география и экономика</text:p>
        <text:p text:style-name="Body">• gallery.html — галерея фотографий</text:p>
        <text:p text:style-name="Body">• app.ts — код на TypeScript</text:p>
        <text:p text:style-name="Body">• app.js — скомпилированный JavaScript</text:p>
        <text:p text:style-name="Body">• style.css — стили</text:p>
        <text:p text:style-name="Body">• images/ — 10 фотографий</text:p>
        <text:p/>
        <text:p text:style-name="Body">GitHub Actions для авто-деплоя</text:p>
      </draw:page>
      
      <!-- Слайд 9: Развёртывание -->
      <draw:page draw:name="Развёртывание" draw:style-name="dp9" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Развёртывание</text:p>
        <text:p text:style-name="Body">Сайт размещён на GitHub Pages:</text:p>
        <text:p/>
        <text:p text:style-name="Body" style:align="center">
          <text:span text:style-name="Strong">https://cawa8.github.io/tichorecksite/</text:span>
        </text:p>
        <text:p/>
        <text:p text:style-name="Body">Автоматическое развёртывание через GitHub Actions</text:p>
        <text:p/>
        <text:p text:style-name="Body">Доступен на всех устройствах:</text:p>
        <text:list>
          <text:list-item>
            <text:p>Десктоп</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Планшет</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Смартфон</text:p>
          </text:list-item>
        </text:list>
      </draw:page>
      
      <!-- Слайд 10: Заключение -->
      <draw:page draw:name="Заключение" draw:style-name="dp10" presentation:layout-name="Title, Content" draw:master-page-name="Default">
        <text:p text:style-name="Title">Заключение</text:p>
        <text:p text:style-name="Body">Проект демонстрирует:</text:p>
        <text:list>
          <text:list-item>
            <text:p>Навыки веб-разработки (HTML/CSS/TS)</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Работу с адаптивным дизайном</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Создание интерактивных элементов</text:p>
          </text:list-item>
          <text:list-item>
            <text:p>Развёртывание на GitHub Pages</text:p>
          </text:list-item>
        </text:list>
        <text:p/>
        <text:p text:style-name="Body">Сайт готов к использованию и может быть дополнен новыми материалами</text:p>
        <text:p/>
        <text:p text:style-name="Body">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</text:p>
        <text:p text:style-name="Body" style:align="center">
          <text:span text:style-name="Strong">Спасибо за внимание!</text:span>
        </text:p>
      </draw:page>
      
    </office:presentation>
  </office:body>
</office:document-content>'''.encode('utf-8')
    
    # Создаём ODP файл
    output_file = os.path.join(doc_dir, 'Презентация_Тихорецк.odp')
    
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('mimetype', mimetype, compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/manifest.xml', manifest_xml)
        z.writestr('meta.xml', meta_xml)
        z.writestr('styles.xml', styles_xml)
        z.writestr('settings.xml', settings_xml)
        z.writestr('content.xml', content_xml)
    
    size = os.path.getsize(output_file) // 1024
    print(f'✓ Презентация создана: {output_file}')
    print(f'  Размер: {size} KB')
    print(f'  Слайдов: 10')
    print(f'')
    print('Содержание:')
    print('  1. Титульный слайд')
    print('  2. О проекте')
    print('  3. Главная страница')
    print('  4. История города')
    print('  5. Галерея')
    print('  6. Технологии')
    print('  7. Функционал')
    print('  8. Структура проекта')
    print('  9. Развёртывание')
    print('  10. Заключение')
    print(f'')
    print('Откройте файл в LibreOffice Impress и добавьте скриншоты!')

if __name__ == '__main__':
    create_odp()
