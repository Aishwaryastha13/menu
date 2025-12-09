from rest_framework import serializers 

class HTMLEmailSerializer(serializers.Serializer):
    subject = serializers.CharField(max_length=255) 
    html_msg = serializers.CharField(
        style={'base_template': 'textarea.html'}, 
        required=True
    )
    recipient_list = serializers.CharField(max_length=500)