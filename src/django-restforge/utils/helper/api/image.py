import base64
from django.core.files.base import ContentFile
from rest_framework import serializers

class Base64ImageField(serializers.ImageField):
    """Custom field to handle base64-encoded images automatically."""

    def to_internal_value(self, data):
        if isinstance(data, str) and data.startswith("data:image"):
            try:
                format, img_str = data.split(";base64,")
                ext = format.split("/")[-1]
                decoded_file = base64.b64decode(img_str)
                return ContentFile(decoded_file, name=f"temp.{ext}")
            except Exception:
                raise serializers.ValidationError("Invalid base64 image format")
        return super().to_internal_value(data)
