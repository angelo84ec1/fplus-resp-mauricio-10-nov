import os
import boto3
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from marca.models import Marca
from urllib.parse import urlparse

# Configura el cliente de S3
s3 = boto3.client(
    's3',
    aws_access_key_id='',
    aws_secret_access_key='',
    region_name='us-east-1'  # ejemplo: 'us-east-1'
)

BUCKET_NAME = 'imagenesfranquiciaplusws'

local_storage = FileSystemStorage()  # storage local para guardar archivos

def download_from_s3(s3_url):
    parsed = urlparse(s3_url)
    key = parsed.path.lstrip('/')
    filename = os.path.basename(key)
    print(f'Intentando descargar: s3://{BUCKET_NAME}/{key}')

    try:
        response = s3.get_object(Bucket=BUCKET_NAME, Key=key)
        content = response['Body'].read()
        return filename, ContentFile(content)
    except Exception as e:
        print(f'❌ Error al descargar {key}: {e}')
        return None, None

def migrar_imagenes_marca():
    campos_imagen = [
        'imagenmarca',
        'imagenlocal',
        'imagenlogo',
        # Agrega más si es necesario
    ]

    marcas = Marca.objects.all()
    print(f'🔍 Total de marcas: {marcas.count()}')

    for marca in marcas:
        print(f'\n➡ Procesando Marca ID: {marca.id}')

        for campo in campos_imagen:
            imagen = getattr(marca, campo, None)
            if not imagen:
                print(f'⚠ {campo} vacío')
                continue

            url = imagen.url
            print(f'🔗 {campo}: {url}')

            if 'amazonaws.com' not in url:
                print(f'✅ Ya es local. Saltando...')
                continue

            filename, content_file = download_from_s3(url)
            if content_file:
                # Guarda el archivo en disco local usando FileSystemStorage
                # La ruta donde se guardará será MEDIA_ROOT + 'photos/franquicia/<campo>/<filename>'
                ruta_guardada = local_storage.save(
                    f'photos/franquicia/{campo}/{filename}',
                    content_file
                )
                # Asigna la ruta relativa guardada al campo del modelo
                setattr(marca, campo, ruta_guardada)
                print(f'✅ {campo} guardado localmente como {ruta_guardada}')
            else:
                print(f'❌ Fallo al migrar {campo} de {url}')

        marca.save()
        print(f'💾 Marca {marca.id} actualizada')

if __name__ == '__main__':
    migrar_imagenes_marca()
