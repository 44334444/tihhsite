#!/usr/bin/env python3
"""Создание fon.jpg для главной страницы"""

import struct

def create_minimal_jpeg(filename, width=1600, height=900):
    """Создание простого JPEG файла"""
    
    # JPEG SOI
    jpeg = b'\xFF\xD8'
    
    # APP0 (JFIF)
    jpeg += b'\xFF\xE0'
    jpeg += struct.pack('>H', 16)
    jpeg += b'JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
    
    # DQT (Quantization Table)
    jpeg += b'\xFF\xDB\x00\x43\x00'
    jpeg += bytes([16] * 64)
    
    # SOF0 (Start of Frame - Baseline)
    jpeg += b'\xFF\xC0'
    jpeg += struct.pack('>H', 17)
    jpeg += b'\x08'
    jpeg += struct.pack('>H', height)
    jpeg += struct.pack('>H', width)
    jpeg += b'\x03\x01\x22\x00\x02\x11\x01\x03\x11\x01'
    
    # DHT (Huffman Table - DC)
    jpeg += b'\xFF\xC4\x00\x1F\x00'
    jpeg += bytes([0] * 16)
    jpeg += bytes(range(12))
    
    # DHT (Huffman Table - AC)
    jpeg += b'\xFF\xC4\x00\xB5\x10'
    jpeg += bytes([0] * 16)
    jpeg += bytes(range(162))
    
    # SOS (Start of Scan)
    jpeg += b'\xFF\xDA\x00\x0C\x03\x01\x00\x02\x11\x03\x11\x00\x3F\x00'
    
    # Минимальные данные MCU
    jpeg += b'\xFF\x00' * 200
    
    # EOI (End of Image)
    jpeg += b'\xFF\xD9'
    
    with open(filename, 'wb') as f:
        f.write(jpeg)
    
    size_kb = len(jpeg) // 1024
    print(f'✓ {filename} создан ({size_kb} KB)')

if __name__ == '__main__':
    import os
    os.makedirs('images', exist_ok=True)
    create_minimal_jpeg('images/fon.jpg')
